"""End-to-end five-scenario validation for task #119 (story #38).

Objective 2.5 / NFR-2 (docs/specs/recommendations-and-alerts.md) call for at
least five simulated vehicle-data scenarios, each validated end to end --
vehicle selection, service-history processing, due-mileage calculation, and
status labeling -- with every scenario producing the expected result.

Each scenario goes through the real API to select a vehicle (resolving its
trim_id by make/model/year/trim, the same path the frontend uses) and log
its service history (POST /users/<id>/vehicles, POST
.../service-records), then reads the vehicle's own saved trim_id and
current_mileage back through GET /vehicles/<id> -- rather than assuming
them -- before calling recommendation_engine.recommend(), the per-service-
type aggregator that #37's child tasks (#117, #118) wire into the dashboard.

**Status (Dec 7, after PR #134 merged #117/#118):** the live
GET /vehicles/<id>/service-records endpoint now attaches a label/window to
every record that exists (app.py's with_label), and the dashboard (#134)
surfaces that. So for a service type with at least one logged record, this
file now also calls the real endpoint (live_labels()) and asserts it agrees
with recommend(). But with_label only ever labels a record that exists --
there is still no route that recommends a service type with zero history,
the way recommend() does by counting a first window from odometer 0. That
means:

- Scenario 2 (every service type has a record): fully verified against the
  live endpoint.
- Scenarios 3 and 4 (one service type has a record, two don't): the one
  with a record is verified live; the other two still go through
  recommend() only, and live_labels() is asserted to omit them entirely --
  pinning down the gap as a test, not just a comment.
- Scenarios 1 and 5 (no service type has a record yet): still go through
  recommend() only. live_labels() is asserted to return nothing at all,
  documenting that a brand-new vehicle gets no live recommendation today.
  Closing #119 for real needs a route that can recommend an unserviced
  service type -- new scope, not done here; tracked on #119 itself.

Existing tests already cover these pieces individually: test_recommendation_
engine.py (label/window math at the engine level), test_label_recalculation.
py (the API's own per-record label), test_service_intervals.py (the interval
data itself). This file is the first to bundle them into named, end-to-end
scenarios, per #119's own definition of done, and the first to check the
due-mileage window (not just the label) at the end-to-end level (NFR-2).
"""
import sqlite3

import pytest

from db.init_db import DEMO_USER_ID
from label_rule import DUE_NOW, DUE_SOON, OVERDUE, WHEN_CONVENIENT
from recommendation_engine import recommend

OIL = "Oil change"
ROTATION = "Tire rotation"
BRAKES = "Brake inspection"

NO_LABEL = {"label": None, "window_start": None, "window_end": None}


@pytest.fixture
def conn(db_path):
    connection = sqlite3.connect(db_path)
    yield connection
    connection.close()


def trim_id(client, make, model, year, trim):
    """Resolve a trim_id by walking make -> model -> year -> trim, the same
    lookup path the frontend uses -- so this file does not depend on the
    seed data's row order the way a hardcoded id would."""
    makes = client.get(f"/makes?q={make}").get_json()["makes"]
    make_id = next(row["id"] for row in makes if row["name"] == make)
    models = client.get(f"/makes/{make_id}/models?q={model}").get_json()["models"]
    model_id = next(row["id"] for row in models if row["name"] == model)
    trims = client.get(f"/models/{model_id}/years/{year}/trims").get_json()["trims"]
    return next(row["id"] for row in trims if row["trim"] == trim)


def type_id(client, name):
    types = client.get("/service-types").get_json()["service_types"]
    return next(row["id"] for row in types if row["name"] == name)


def add_vehicle(client, a_trim_id):
    response = client.post(f"/users/{DEMO_USER_ID}/vehicles", json={"trim_id": a_trim_id})
    assert response.status_code == 201
    return response.get_json()["vehicle"]["id"]


def log_service(client, vehicle_id, service_type, mileage):
    body = {
        "service_type_id": type_id(client, service_type),
        "service_date": "2026-11-01",
        "mileage": mileage,
        "notes": None,
    }
    response = client.post(f"/vehicles/{vehicle_id}/service-records", json=body)
    assert response.status_code == 201


def set_mileage(client, vehicle_id, mileage):
    response = client.patch(f"/vehicles/{vehicle_id}", json={"current_mileage": mileage})
    assert response.status_code == 200


def history(client, vehicle_id):
    """The vehicle's persisted service history, in the shape recommend() wants."""
    records = client.get(
        f"/vehicles/{vehicle_id}/service-records"
    ).get_json()["service_records"]
    return [{"service_type": r["service_type"], "mileage": r["mileage"]} for r in records]


def run_recommend(client, conn, vehicle_id):
    """Read the vehicle's own saved trim_id and current_mileage back through
    the API and run them through recommend() -- so a PATCH that silently
    failed to save, or a vehicle saved under the wrong trim, would show up
    as a test failure instead of being masked by a value this file assumed."""
    saved = client.get(f"/vehicles/{vehicle_id}").get_json()["vehicle"]
    return recommend(
        conn, saved["trim_id"], saved["current_mileage"], history(client, vehicle_id)
    )


def live_labels(client, vehicle_id):
    """Each service type's label/window exactly as the live API reports it
    today -- built the same way the dashboard (#134) does: GET the vehicle's
    service records (each already carrying label/window_start/window_end
    from app.py's with_label) and keep only the highest-mileage record per
    service type. A type with no logged record is absent here entirely --
    there is no route yet that recommends an unserviced service type."""
    records = client.get(f"/vehicles/{vehicle_id}/service-records").get_json()["service_records"]
    latest: dict[str, dict] = {}
    for record in records:
        kind = record["service_type"]
        if kind not in latest or record["mileage"] > latest[kind]["mileage"]:
            latest[kind] = record
    return {
        kind: {
            "label": record["label"],
            "window_start": record["window_start"],
            "window_end": record["window_end"],
        }
        for kind, record in latest.items()
    }


def test_scenario_1_brand_new_camry_le_with_no_service_history_yet(client, conn):
    """Just bought, nothing serviced yet, 4,600 miles on the odometer.

    Both 5,000-mile services (rotation, brakes) are close enough to count as
    Due Soon; the 10,000-mile oil change is still far off (FR-1, FR-3)."""
    vehicle_id = add_vehicle(client, trim_id(client, "Toyota", "Camry", 2020, "LE"))
    set_mileage(client, vehicle_id, 4600)
    result = run_recommend(client, conn, vehicle_id)
    assert result[OIL] == {"label": WHEN_CONVENIENT, "window_start": 10000, "window_end": 10000}
    assert result[ROTATION] == {"label": DUE_SOON, "window_start": 5000, "window_end": 5000}
    assert result[BRAKES] == {"label": DUE_SOON, "window_start": 5000, "window_end": 5000}
    # Known gap (#119): no record exists yet for any service type, so the
    # live dashboard shows nothing here at all, even though two services
    # are actually Due Soon.
    assert live_labels(client, vehicle_id) == {}


def test_scenario_2_camry_se_fully_serviced_mid_life(client, conn):
    """Oil, rotation and brakes all logged partway through the vehicle's
    life, not on a clean 5,000/10,000-mile multiple -- real owners don't
    service exactly on the manufacturer's number. A second, earlier oil
    change is logged first to prove the engine picks the higher-mileage
    (truly most recent) record rather than whichever was logged first. The
    odometer now sits exactly on the window those mileages produce for
    rotation and brakes (FR-4, Due Now), while the next oil change is still
    7,000 miles out."""
    vehicle_id = add_vehicle(client, trim_id(client, "Toyota", "Camry", 2020, "SE"))
    log_service(client, vehicle_id, OIL, 1000)  # superseded by the 10,000 record below
    log_service(client, vehicle_id, OIL, 10000)
    log_service(client, vehicle_id, ROTATION, 8000)
    log_service(client, vehicle_id, BRAKES, 8000)
    set_mileage(client, vehicle_id, 13000)
    result = run_recommend(client, conn, vehicle_id)
    assert result[OIL] == {"label": WHEN_CONVENIENT, "window_start": 20000, "window_end": 20000}
    assert result[ROTATION] == {"label": DUE_NOW, "window_start": 13000, "window_end": 13000}
    assert result[BRAKES] == {"label": DUE_NOW, "window_start": 13000, "window_end": 13000}
    # Every service type has a record, so this scenario is fully verifiable
    # against the live dashboard endpoint (#117/#118), not just recommend().
    live = live_labels(client, vehicle_id)
    assert live[OIL] == result[OIL]
    assert live[ROTATION] == result[ROTATION]
    assert live[BRAKES] == result[BRAKES]


def test_scenario_3_corolla_l_overdue_on_everything(client, conn):
    """One oil change logged long ago at 5,000 miles; rotation and brakes
    never logged at all. The odometer is now at 16,000, past every window,
    so every service type is overdue (FR-5) -- including the two with no
    history, whose first window is still counted from an odometer of 0
    (recommendation_window.py)."""
    vehicle_id = add_vehicle(client, trim_id(client, "Toyota", "Corolla", 2021, "L"))
    log_service(client, vehicle_id, OIL, 5000)
    set_mileage(client, vehicle_id, 16000)
    result = run_recommend(client, conn, vehicle_id)
    assert result[OIL] == {"label": OVERDUE, "window_start": 15000, "window_end": 15000}
    assert result[ROTATION] == {"label": OVERDUE, "window_start": 5000, "window_end": 5000}
    assert result[BRAKES] == {"label": OVERDUE, "window_start": 5000, "window_end": 5000}
    # Oil has a record, so it's verifiable live. Rotation and brakes are
    # just as overdue, but neither has ever been logged, so neither one
    # exists for the live dashboard to show yet -- the same known gap as
    # scenario 1, just for two of three service types instead of three.
    live = live_labels(client, vehicle_id)
    assert live[OIL] == result[OIL]
    assert ROTATION not in live
    assert BRAKES not in live


def test_scenario_4_civic_ex_has_no_manufacturer_interval_data(client, conn):
    """Honda publishes no fixed-mileage schedule we have confirmed yet
    (db/service_interval_data.py), so even a serviced, high-mileage Civic
    has nothing to label (FR-13's "no interval data" branch). This scenario
    is deliberately exercising the "no data" branch, not a Civic-specific
    fact -- once Honda interval data is added, this test will need a
    different trim (or to be rewritten) to keep covering that branch."""
    vehicle_id = add_vehicle(client, trim_id(client, "Honda", "Civic", 2019, "EX"))
    log_service(client, vehicle_id, OIL, 20000)
    set_mileage(client, vehicle_id, 25000)
    result = run_recommend(client, conn, vehicle_id)
    for service_type in (OIL, ROTATION, BRAKES):
        assert result[service_type] == NO_LABEL
    # Oil has a record, so with_label runs on it live and (correctly) also
    # finds no interval data -- same NO_LABEL result, verifiable live.
    # Rotation and brakes were never logged, so they're absent from the
    # live response regardless of the missing interval data.
    live = live_labels(client, vehicle_id)
    assert live[OIL] == NO_LABEL
    assert ROTATION not in live
    assert BRAKES not in live


def test_scenario_5_camry_le_saved_but_no_mileage_entered_yet(client, conn):
    """Vehicle is saved but nothing has been logged and no mileage has been
    entered -- nothing to label yet (FR-13's other branch: current_mileage
    is None). No service record is logged here on purpose: logging one
    would raise current_mileage automatically (app.py's
    raise_current_mileage), which would defeat the point of this scenario."""
    vehicle_id = add_vehicle(client, trim_id(client, "Toyota", "Camry", 2020, "LE"))
    result = run_recommend(client, conn, vehicle_id)
    for service_type in (OIL, ROTATION, BRAKES):
        assert result[service_type] == NO_LABEL
    # Known gap (#119): nothing has ever been logged, so the live dashboard
    # has nothing to show for this vehicle at all.
    assert live_labels(client, vehicle_id) == {}
