# Project Proposal — Vehicle Maintenance Logger

**Department of Computer Science**
**CPSC 490 Undergraduate Seminar in Computer Science — Proposal for Capstone Project**

**Group 09 — Sigma Squad** · Sponsor: independent

**Authors**:
| Name | Username |
| -- | -- |
|Ward, Tyler|@TylerWard741|
|Partain-Martinez, Mathieu|@Mathieu2303|
|Mojica Arevalo, Hector Samuel|@TamtungOS|
|Chien, Ethan|@ready2pullallnighters|
|Velasco, Emily|@emilyvlsco|
Date: 2026-10-09

---

## 0. Abstract

Vehicle maintenance and car servicing is essential to the reliability and efficiency of a vehicle.  Despite its importance, the process as a whole can be quite overwhelming.  Automakers provide an owner’s manual, but they do not prioritize conciseness, adaptability, and they do not account for the user's ability to interpret it or the user’s automotive knowledge. After years of operation, car owners will accumulate all kinds of receipts, invoices, and documents that detail services that were already completed. These documents need to be manually accounted for to effectively determine service requirements for a vehicle.  
To better manage vehicle maintenance records and provide the most accurate logs for car owners, the project proposed focuses on a vehicle maintenance logger.  The logger will prioritize organization, adaptability, and accuracy, all while maintaining a user friendly system.  Users of the maintenance logger will be able to input vehicle specifications into the system: make, model, year, and existing records. The information will be processed, organized, and used to provide logical recommendations for future services. Automatic mileage tracking, DIY maintenance logs, a parts finder, climate based recommendations, and maintenance reminders are a few of the key features proposed. 
The following proposal will discuss in further detail, the main issue to be solved with current vehicle maintenance processes.  It will examine existing applications and propose a new system with more distinguishing features. The proposal is intended to recommend improvements to already existing features, as well as incorporate newly developed ones. The project's goals and the intended direction for a reliable vehicle management system will also be specifically outlined. 

## 1. Introduction

Background for a non-car person:
With every vehicle, there are slightly different mechanical configurations to the chassis to the engine and everything in between, like the transmission and the drive shaft and the ways that the wheels are connected and the different types of transmission and different types of brakes, like drums versus disc brakes. Every vehicle has a different configuration, and different configurations like this require different care instructions.
In the automotive world, there are several different companies who manufacture different lines of vehicles. These are referred to as manufacturers. When we discuss vehicles, and we reference who made them, we might refer to it as the “make“. When a manufacturer creates a vehicle, they create a specific “model“. For example, many people know the Toyota Prius. In that case, Toyota is the manufacturer and Prius is the name of the model.
If a manufacturer has a lot of success with a certain model, they will usually reproduce it again on some kind of interval, possibly yearly. Each year, the model is updated slightly with new features and improvements. Even with the same model of vehicle from the same manufacturer, differing year productions of it will require different regular maintenance and service from that of its other year models.
The manufacturers lay this all out clearly and specifically in a booklet that always comes with a new vehicle that is called the drivers manual or owner’s manual. The information contained in the manuals goes over a wide range of topics, and one of the topics includes suggested regular maintenance. It usually gives a list or table showing the different services that the vehicle needs and it gives you a number of how many miles the vehicle will need to have its service done after. It might recommend that an oil or oil filter change for a vehicle is done every 3000 miles. The user is expected to perform that service on the vehicle at or before that mileage interval in order to keep the vehicle in proper working order.
The vehicle maintenance logger is an idea for a web app and/or mobile apps that serves as a sort of journal and reminder and logger for an individuals vehicle maintenance.
One of the team member’s current vehicle, a 2010 Chevy Silverado, was sold to him by his grandparents. They were the original owners and from the day they bought the truck, they saved a record of basically everything regarding the truck throughout its life. Every oil change, new tires, damage repair, transmission fluid replacement, etc., everything was all saved.
It was plastic tote bin full of many papers. There are plenty of 8 1/2×11 sized papers, small receipts, pamphlets, the owners manual, other pink and yellow receipt type papers that are odd sizes, all sorts of documents. This is very useful information to have as the buyer of the vehicle, but the amount of documentation is overwhelming. It would take a lot of dedication to sit down and read through it and use it to determine what sort of service to do next on the vehicle and at what mileage. An app that can process these records with minimal human overhead can save a lot of time.
Not having the information to make the appropriate judgment on the vehicle has its consequences. The Chevy’s entire transmission had to be replaced because the fluid was so incredibly bad. If I had transmission fluid check done and flushed way earlier, then I would've saved myself plenty of money on that transmission replacement.
Why this matters:
If one does not change their tires before the tread gets too shallow, they run the risk of losing traction while driving and can end up injuring themselves and other people. If one does not replace their brake pads before they wear too thin, they will lose their stopping power and run the risk of injuring themselves and other people. These sorts of things are more serious and should be taken more seriously.
Anything that gets skipped causes the vehicle to deteriorate in a way that it is not supposed to if the owner had been following the proper maintenance and that deterioration of the vehicle will result in reduction to their safety and their passengers safety, and the safety of other drivers around them, the resale value of the vehicle will go down because people want to buy vehicle vehicles in good condition and will not pay as much for a vehicle and worse condition, and warranties may be voided if regular maintenance that is advised by the manufacturer is not kept up with by the owner.
This would be valuable for so many people because the average person does not keep up with all the regular recommended services of their vehicles to begin with. It's hassle some to keep track of and people don't want to consult the user manual that their car came with to determine which service is needed that which mileage and then keep track of which services they have done and they do not have have any will or desire to memorize the mileage, unless there was a convenient app that did it for them.

### 1.1 Related Work


Vehicle maintenance tracking is a crowded space. We surveyed five currently active products as well as the calendar app that many users use to keep track of maintenance. We compared them on the feature set that applies to our project such as: record keeping with support for import/export, how reminders are triggered and prioritized, AI assistance, platform coverage, and what users get with the free tier.

| Existing approach | What it does | Pros | Cons | Why ours differs |
|---|---|---|---|---|
| CARFAX Car Care [1] - [3] | Using a vehicle's VIN or plate, shows the maintenance schedule recommended by the manufacturer, displays service history by CARFAX network shops, and sends alerts for service or recalls. | Free. Almost no data entry. History can include work done by previous owners | History only populates with CARFAX partnered shop reports. | Ours will allow owners to import records including physical reports and rank upcoming service by urgency. |
| Drivvo [4],[5] | Logs fuel, expenses, income, services, and routes, sends reminders, renders reports and charts, even allows fleet management. Web, iOS, and Android support. | All three major platforms with sync features. Widespread usage. | Free tier has ads. Additional features require a paid plan. Fleet plans are subscription based. Aimed towards fleets and for-hire drivers. | No ads or paid tier. Narrower scope, created for the individual owner rather than fleets. |
| Simply Auto [6]-[8] | Logs fill ups, services, expenses, and trips. Sends reminders based on mileage or date. Automatic trip logging with GPS or Bluetooth. Receipt capture. Cloud sync. | Mileage based reminders in free tier. Automatic trip logging. Low price. | Web access, PDF receipts, ad removal with paid tier. iOS app last updated March 24, 2022. Android app last updated October 10, 2024. Legacy interface. Automatic trip logging limited to 15 trips/month. | Ours will have web access for every user regardless of paid tier status, actively maintained app on all three platforms with support for bulk import of old records. |
| GarageHub [9]-[11], [13], [14] | Maintenance log with photos and costs, parts inventory, to-fix lists, mileage based reminders, and an AI assistant that reads the user's records before replying. Batch receipt scanning with CSV import with a ranked "Up Next" list. Web, iOS, and Android. | AI answers use user's history for context. Mileage based reminders. Bulk history import with reminders ordered by urgency. | Subscription with a limited free tier of 1 vehicle, 50 service logs, and 15 AI messages/month with a 10-entry import cap. Targeted towards hobby mechanics and project cars. | Closest competitor. Our focus is everyday owners, no paid tiers. |
| MECH AI [12] | AI Repair assistant. Vehicle specific chat, OBD2 reading, repair guides, wiring diagrams, and parts search. Saves garage and maintenance history | Most diagnostic potential with repair help. Web, iOS, and Android. | Free tier is limited to 3 AI messages/day. Targeted for just fixing a problem rather than vehicle maintenance. | Our project will use AI to answer questions about owner's records and schedule, supports record-keeping from repairs. |
| Calendar App | Owner estimates a date for every service and reminder. | Free, pre-installed on devices. | Owner must manually log mileage intervals to their calendar by each respective trip date. No service history. | Reminders follow tracked mileage, history lives alongside it. |

Surveying the aforementioned competing products, we primarily focused on two, Drivvo and GarageHub. Drivvo's feature set includes logging, reminders, reports, as well as support for Web, iOS, and Android [4]. GarageHub includes importing old receipts, ranking upcoming service by urgency, even answering service questions from the owner’s own service history, as well as support for Web, iOS, and Android [9], [13], [14]. With multiple competitors already in circulation, our Vehicle Maintenance Logger project isn't unique with GarageHub being the closest competitor. 

Building off of our inspiration to create our own vehicle maintenance logger, our starting point is importing old records into a usable vehicle history. GarageHub offers this, but only the first 10 imported entries are free [13], which a vehicle with a long service history would use up quickly. GarageHub also caps its AI messages [10] with MECH AI having its maintenance schedule locked behind a paid tier [12]. Simply Auto does provide automatic trip detection, however it is limited to 15 trips a month with more locked behind a paid tier [6], and Drivvo shows ads without a subscription [4]. Our application is intended to be the most accessible by vehicle owners wanting to take the initiative of properly maintaining their investment by being free from ads and paid tiers.

MECH AI is another platform for vehicle maintenance, however their focus is for people who work on their own vehicles, similar to GarageHub. GarageHub supports parts inventories and build logs, and MECH AI provides wiring diagrams. As described in Section 1, our users should not have to read the manual cover to cover. They need a guided setup and straightforward answers on what is urgent and what can wait. Another implementation we look for is to provide climate-based recommendations, meaning that our platform would adjust service recommendations to the climate the vehicle is driven in. 

Finally, we seek to provide a platform that would act as a central hub for vehicle owners where record keeping, automatic mileage tracking, DIY service help, and finding parts live in one place. This could be seen as a consolidated platform combining at least two of the products above.

### 1.2 Problem Statements

> Briefly state the problem to solve in this project.

**P1: Maintenance Record Management**

Vehicle maintenance records can be lengthy, disorganized, and spread across various documents. Manually accessing these records can make it difficult to determine a vehicle's maintenance history. Vehicles of different makes, models, years, and trims require different services at different times. 

**P2: Determining Maintenance Requirements and Urgency**

Future vehicle services depend on previous services, a vehicle's specifications, and current mileage. Vehicle owners may have difficulty recognizing which services require immediate action and which services can wait. 

| Problem | Addressed by |
|---|---|
| P1: Maintenance Record Management | G1: Centralized Vehicle Data & Maintenance Tracking |
| P2: Determining Maintenance Requirements and Urgency | G2: Scheduled Maintenance Recommendations & Alerts |

## 2. Goals and Objectives

Features such as automatic mileage tracking, DIY maintenance logs, a parts finder, and climate-based recommendations are not part of the version one scope. We intend to implement these later as stretch goals. This will allow us to keep version one achievable this semester, it allows us to put the core value (due-next maintenance) first, and it allows us more time to research and verify how we should implement these features.

**Goal 1: Centralized Vehicle Data & Maintenance Tracking** (Epic [epic:#27](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/27))

Enable users to identify their exact vehicle, enter or import its service history, and access accurate maintenance records across desktop and mobile browsers.

**Objectives**

**1.1.** Implement a vehicle database and selection interface that allows users to identify a vehicle by make, model, year, and trim, and save the selected vehicle to their account. ([story:#29](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/29))

**1.2.** Implement a database schema and REST API supporting create, read, update, and delete (CRUD) operations for vehicles and service records, including service date, mileage, service type, and notes. ([story:#30](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/30))

**1.3.** Develop an interface that allows users to enter service history manually or import existing service-history data, with imported records validated before being saved. ([story:#31](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/31))

**1.4.** Build a responsive dashboard that displays each vehicle's maintenance history and supports vehicle and service-record management on desktop and mobile browsers. ([story:#32](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/32))

**1.5.** Create automated tests covering vehicle selection, service-history entry and import, and maintenance-record API endpoints, with all tests passing in continuous integration (CI). ([story:#33](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/33))

**Goal 2: Scheduled Maintenance Recommendations & Alerts** (Epic [epic:#28](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/28))

Provide accurate, mileage-based maintenance recommendations and clearly communicate when maintenance is urgent versus when it can be completed at the user's convenience.

**Objectives**

**2.1.** Develop a recommendation engine that uses the selected vehicle's make, model, year, trim, current mileage, and service history to calculate the next recommended service and its due mileage. ([story:#34](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/34))

**2.2.** Support next-service recommendations for at least three common service types: oil changes, tire rotations, and brake inspections. ([story:#35](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/35))

**2.3.** Assign and display an urgency label of either "Urgent" or "When convenient" for each applicable maintenance recommendation, using documented mileage-based rules. ([story:#36](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/36))

**2.4.** Display dashboard alerts for services that are overdue or within 500 miles of their recommended due mileage, applying the appropriate urgency label. ([story:#37](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/37))

**2.5.** Validate vehicle selection, service-history processing, due-mileage calculations, and urgency labels against at least five simulated vehicle-data scenarios, with every scenario producing the expected result. ([story:#38](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/38))

## 3. Proposed Approaches

### Proposed Approach

The team’s approach is to build the recommendation logic around the user’s exact vehicle. The user selects their make, model, year, and trim and enters or imports their service history. That gives one organized record and addresses P1. The backend will then match the vehicle to its recommended service intervals, which come from verified sources such as owner’s manuals and dealer specifications. It compares those intervals against the vehicle’s current mileage and past services to work out when each service is next due. Each recommendation gets a simple label, “Urgent” or “When convenient,” based on documented mileage rules, so owners can see at a glance what needs attention now and what can wait. This addresses P2.

### Alternatives and Trade-offs

**Rule-based vs. AI-generated recommendations.** Competitors like GarageHub and MECH AI use AI to answer service questions. AI is flexible, but its answers can be hard to verify and those features are often behind a paywall. We will be choosing rules built from manufacturer specs because they are predictable, testable, and the information is free. The trade-off is that new vehicles and service types have to be added by hand.

The proposed tech stack is explained in §4.

## 4. Required Environment, Resources, and Planned Activities

### 4.1 Development Environment

The Vehicle Maintenance Logger will use a web-based architecture consisting of a frontend interface, backend application, and database. Each component will serve a different purpose in allowing users to manage their vehicles, record maintenance history, and receive recommendations for upcoming services.

The frontend will use React, TypeScript, and Tailwind CSS. React will be used to create the application's user interface.  The interface includes the dashboard, vehicle selection, service-history management, and maintenance recommendations. TypeScript will provide type checking to help identify errors during development and Tailwind CSS will support consistent styling and layouts for both desktop and mobile browsers.

The backend will use Python with the Flask web framework [15]. Flask will handle requests from the frontend, process vehicle and service-history information, validate user input, and support the application's REST API. Python will also be used to implement the logic for determining upcoming maintenance services based on vehicle specifications, current mileage, and previous service records.

SQLite has been selected as the database for the initial prototype. Its role is to store vehicle information, maintenance records, and other data required by the application. This database was chosen for its lightweight and compact nature.  It does not require a separate database server, making it suitable for early development and testing.

The hosting platform has not yet been finalized. Deployment options will be evaluated based on compatibility with the selected technologies and the requirements of the completed application.

| Component | Technology | Purpose |
|---|---|---|
| Frontend | React, TypeScript, Tailwind CSS | Build the dashboard, forms, and user interface |
| Backend | Python, Flask | Handle application logic, REST API requests, and data validation |
| Database | SQLite | Store vehicle information and maintenance records during prototype development |
| Hosting | To be determined | Deploy the application for online access |

### 4.2 Software Tools and Resources

The development of the Vehicle Maintenance Logger will require several software tools to support programming, collaboration, testing, and documentation. The team will use GitHub as the primary platform for managing the project repository, tracking issues, reviewing changes, and organizing development tasks.

Git will be used for version control and allows team members to work on separate branches without directly modifying the main development branch. Changes will be submitted through pull requests targeting the develop branch and every pull request will be reviewed by another team member before merging.  GitHub Actions will also support continuous integration by running automated checks on submitted changes. These checks will help identify problems with repository structure and application functionality.

Visual Studio Code can be used as a development environment for writing and editing application files. Node.js and npm will support the frontend development environment by managing dependencies and development tools for React and TypeScript [16].

For system documentation and design, the team will use various diagramming applications (draw.io, dbdiagram.io, Miro, Excalidraw) to create diagrams illustrating the application's architecture, data relationships, and user navigation. The applications used will vary depending on specific requirements and team member preferences. These diagrams will be stored in the GitHub repository alongside their editable source files.

| Tool | Purpose |
|---|---|
| GitHub | Repository management, issue tracking, pull requests, and collaboration |
| Git | Version control and branch management |
| GitHub Actions | Automated testing and repository validation |
| Visual Studio Code | Writing and editing source code |
| draw.io, dbdiagram.io, Miro, etc. | Creating system architecture and design diagrams |
| Node.js and npm | Frontend dependency management and development |
| Python | Backend programming and application logic |
| Markdown | Writing project documentation and specifications |

### 4.3 Required Skills

The Vehicle Maintenance Logger will require knowledge of frontend development, backend programming, database management, and software testing.

Frontend development skills will be necessary to build the dashboard, vehicle selection interface, and service-history entry screens. Knowledge of React, TypeScript, HTML, and CSS will help the team create an interface that is accessible through both desktop and mobile browsers.

Backend development will require Python programming and familiarity with the Flask framework. These skills will be used to process requests, validate information, manage database operations, and calculate upcoming maintenance recommendations.

Database design skills will be necessary to organize vehicle information and service-history records. The team will need to understand relational databases, data relationships, and create, read, update, and delete operations.

Data validation will also be important because users must be able to manually enter or import existing service records. The application must identify missing or invalid information before saving records.

Finally, testing and debugging skills will help the team verify that the application functions as expected. Git and GitHub knowledge will support collaboration, code reviews, and maintaining an organized development process.

| Required Skill | Application |
|---|---|
| Frontend Development | Creating responsive dashboards, forms, and navigation |
| Python Programming | Implementing backend functionality and maintenance calculations |
| REST API Development | Connecting the frontend and backend |
| Database Design | Organizing vehicles, service records, and related information |
| Data Validation | Checking user input and imported maintenance records |
| Testing and Debugging | Verifying functionality and correcting errors |
| Git and GitHub | Managing collaborative development and pull requests |

### 4.4 System Architecture and Design Diagrams

The Vehicle Maintenance Logger will use a frontend, backend, and database to manage vehicle information and provide maintenance recommendations. The frontend will allow users to interact with the application, while the backend will process requests and communicate with the database.

The backend will use Python and Flask to process requests from the frontend, validate vehicle and service records, and support maintenance recommendation calculations. SQLite will be used to store vehicle information and maintenance records during prototype development.

The high-level architecture diagram will illustrate how these components communicate with one another, including the interaction between the frontend, backend, and database.  The system context diagram will show the boundaries of the Vehicle Maintenance Logger and how users interact with the application to manage their vehicles and maintenance information.

Figure 1 demonstrates how users navigate through the Vehicle Maintenance
Logger, including vehicle selection, service history management,
manual entry, importing records, and validation before saving.

![Dashboard and service-entry screen flow](../docs/design/diagrams/screen-flow.png)

*Figure 1 — Dashboard and Service Entry Screen Flow.*

Figure 2 shows what version one covers and who uses it from the outside.

![System context diagram](../docs/design/diagrams/system-context.png)

*Figure 2 — System context. This shows where version one ends. The vehicle
owner is the only person outside the system, and we haven't picked any
third-party services yet.*

Figure 3 breaks the system into its main parts: the React front end, the Flask
API, the recommendation engine, and the SQLite database.

![High-level architecture diagram](../docs/design/diagrams/architecture.png)

*Figure 3 — High-level architecture. These are the main pieces and how they
fit together. Solid boxes and arrows already have code on an open branch.
Dashed ones are required by one of our objectives but haven't been built yet.*

Figure 4 shows the proposed Entity-Relationship model. Each table's Primary Key will be id and the various Foreign Keys
will consist of make_id, model_id, trim_id, user_id, service_type_id and vehicle_id.

Currently there are 3 dashed border tables, meaning they are proposed: schedule_rules, service_types, and service_records.

![ER Model Diagram: includes vehicles, service history, schedule rules(makes → models → trims, users’ saved vehicles, and service records attached to a saved vehicle.)](../docs/design/diagrams/er-model.png)

*Figure 4 — Entity-Relationship Model*

Figure 5 shows the proposed sequence flow for calculating next service on a vehicle. This includes
the calls from the React UI to Flask API, which then queries the SQLite database. The resulting data paths back
to the user with the API from the return data the recommendation engine calculates with due mileage, miles left, and a  label.

![Sequence Diagram for next-service calculations (user → frontend → API → database, then API → engine → back)](../docs/design/diagrams/next-service-sequence.png)

*Figure 5 — Next-Service Sequence Diagram*

### Specification and design documents

**Every specification and design document the team writes is listed here**
with the objective it serves. This section is the index of the project's
technical detail: §3 holds the argument, §4 holds the documents that make it
buildable. CI gate G9 fails if a document exists in `docs/specs/` or
`docs/design/` that this section does not link.

| Document | Kind | Covers | Issues |
|---|---|---|---|
| [docs/design/architecture.md](../docs/design/architecture.md) | design | system context and high-level architecture | #27, #28, #29, #30, #34, #36, #51 |
| [docs/design/screen-flow.md](../docs/design/screen-flow.md) | design | dashboard, vehicle selection, service-history entry and import | #29, #31, #32, #53 |
| [docs/design/maintenance-dashboard.md](../docs/design/maintenance-dashboard.md) | design | what the dashboard shows and does: vehicle list, service history, edit and delete, phone-width layout | #27, #32 |
| [docs/specs/vehicle-service-api.md](../docs/specs/vehicle-service-api.md) | specification | API spec that outlines our database schema and REST API implementation for Creating, Reading, Updating, and Deleting (CRUD) operations for vehicles and service records. | #30 |
| [docs/specs/recommendations-and-alerts.md](../docs/specs/recommendations-and-alerts.md) | specification | Status labels and dashboard for recommended services (epic #28) | #50, #34, #35, #36, #37, #38 |
| [docs/specs/recommendation-engine.md](../docs/specs/recommendation-engine.md) | specification | which service types the recommendation engine supports and the reference data it reads | #28, #35 |
| [docs/specs/vehicle-selection.md](../docs/specs/vehicle-selection.md) | specification | This spec covers choosing a vehicle with its make, model, year and trim, and saving it to an account. | #29 |
| [docs/specs/vehicle-data-and-tracking.md](../docs/specs/vehicle-data-and-tracking.md) | specification | Specification for epic #27: vehicle data upload and tracking, CRUD requirements, and service-history entry/import. | #27, #29, #30, #31, #49 |

### Planned activities — the work items

The goals and objectives live in §2 as epics and user stories. **This section
links every *other* work item: features, enhancements, bugs, tasks, and
sub-tasks** — the concrete activities that deliver those objectives. CI gate
G8 fails if such an issue exists that this section does not link.

| Issue | Type | Activity | Parent | Owner | Sprint |
|---|---|---|---|---|---|
| [task:#5](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/5) | Task | Write proposal section 2 Goals and Objectives | -- | @Mathieu2303 | Sprint 1 |
| [task:#6](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/6) | Task | Write proposal section 1.1 Related Work as a comparative table plus argument | -- | @TamtungOS | Sprint 1 |
| [task:#7](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/7) | Task | Write proposal section 1.2 Problem Statements (P1..Pn) mapped to the goals | -- | @emilyvlsco | Sprint 1 |
| [task:#8](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/8) | Task | Rework proposal Abstract and Introduction to match the skeleton and fix known problems | -- | @ready2pullallnighters | Sprint 1 |
| [task:#9](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/9) | Task | Fix proposal section 7 AI Usage and section 8 References | -- | @TamtungOS | Sprint 1 |
| [task:#10](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/10) | Task | Fill proposal.md header fields and list every Sprint 1 issue in section 4 | -- | @ready2pullallnighters | Sprint 1 |
| [task:#11](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/11) | Task | Replace develop's template README with the real project README | -- | @Mathieu2303 | Sprint 1 |
| [task:#12](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/12) | Task | Review and merge the instructor's open PRs [2](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/pull/2) and [4](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/pull/4) into develop | -- | @emilyvlsco | Sprint 1 |
| [task:#13](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/13) | Task | Fill docs/development-plan.md (team charter, QA rotation, AI rules, risk register) | -- | @TylerWard741 | Sprint 2 |
| [task:#14](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/14) | Task | Add the three board views and put every issue on the project board | -- | @TylerWard741 | Sprint 1 |
| [task:#15](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/15) | Task | Write the Sprint 1 review (docs/sprint-reviews/sprint-1.md) at the sprint boundary | -- | @TylerWard741 | Sprint 1 |
| [task:#19](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/19) | Task | Write the initial HW4 proposal draft and archive it in the repo for the team to refine | -- | @TylerWard741 | Sprint 1 |
| [task:#44](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/44) | Task | Convert proposal issue references to typed links and list #16-#18 in section 4 | -- | @TylerWard741 | Sprint 1 |
| [task:#46](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/46) | Task | Merge develop into main at the end of Sprint 1 | -- | @TylerWard741 | Sprint 1 |
| [task:#16](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/16) | Task | Write proposal section 3 Proposed Approaches | -- | @Mathieu2303 | Sprint 2 |
| [task:#17](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/17) | Task | Write proposal section 4 Environment, Resources and Planned Activities (with diagrams) | -- | @emilyvlsco | Sprint 2 |
| [task:#49](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/49) | Task | Write the specification for epic #27 (vehicle data and maintenance tracking) | -- | @ready2pullallnighters | Sprint 2 |
| [task:#50](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/50) | Task | Write the specification for epic #28 (recommendations and alerts) | -- | @TylerWard741 | Sprint 2 |
| [task:#51](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51) | Task | Draw the architecture and system context diagrams | -- | @Mathieu2303 | Sprint 2 |
| [task:#52](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/52) | Task | Draw the ER diagram and the next-service sequence diagram | -- | @TamtungOS | Sprint 2 |
| [task:#53](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/53) | Task | Draw the dashboard and entry screen flow | -- | @emilyvlsco | Sprint 2 |
| [task:#54](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/54) | Task | Build the prototype skeleton and smoke run | -- | @ready2pullallnighters | Sprint 2 |
| [task:#55](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/55) | Task | Update proposal section 4 index and clean up section 1 | -- | @TylerWard741 | Sprint 2 |
| [task:#56](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/56) | Task | Write the Sprint 2 review and the release PR | -- | @TylerWard741 | Sprint 2 |
| [task:#57](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/57) | Task | Add Sprint 2 task rows to proposal section 4 (gate G8) | -- | @TylerWard741 | Sprint 2 |
| [task:#59](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/59) | Task | Change Objective 2.3 from two labels to four (#36, epic #28) | -- | @TylerWard741 | Sprint 2 |
| [task:#63](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/63) | Task | Vehicle database schema and seed data | #29 | @Mathieu2303 | Sprint 2 |
| [task:#18](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/18) | Task | Write proposal section 5 Project Outcomes and section 6 Project Timeline (the CPSC 491 plan) | -- | @ready2pullallnighters | Sprint 3 |
| [task:#72](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/72) | Task | Implement the When Convenient/Due Soon/Due Now/Overdue label rule | #36 | @Mathieu2303 | Sprint 3 |
| [task:#73](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/73) | Task | Add current-mileage entry that replaces the stored value and recalculates labels | #34 | @TylerWard741 | Sprint 3 |
| [task:#74](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/74) | Task | Prompt the user for missing data before showing recommendation labels | #34 | @TylerWard741 | Sprint 3 |
| [task:#75](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/75) | Task | Add recommended-interval reference data for oil changes, tire rotations, and brake inspections | #35 | @ready2pullallnighters | Sprint 3 |
| [task:#76](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76) | Task | Wire the three service types into the recommendation engine's calculation | #35 | @ready2pullallnighters | Sprint 3 |
| [task:#77](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/77) | Task | Build the dashboard page listing each vehicle's maintenance history | #32 | @ready2pullallnighters | Sprint 3 |
| [task:#78](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/78) | Task | Make the dashboard responsive for mobile screen widths | #32 | @ready2pullallnighters | Sprint 3 |
| [task:#79](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/79) | Task | Add dashboard UI to edit and delete vehicles and service records | #32 | @ready2pullallnighters | Sprint 3 |
| [task:#80](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/80) | Task | Add Sprint 3 child-task rows to proposal section 4 | -- | @TylerWard741 | Sprint 3 |
| [task:#81](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81) | Task | Build the service-records schema and CRUD API (per vehicle-service-api.md) | #30 | @TamtungOS | Sprint 3 |
| [task:#83](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/83) | Task | Add a board-card-movement reminder to shared CLAUDE.md | -- | @TylerWard741 | Sprint 3 |
| [task:#85](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/85) | Task | Build the manual service-record entry form | #31 | @emilyvlsco | Sprint 3 |
| [task:#86](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/86) | Task | Build the service-history import/upload interface | #31 | @emilyvlsco | Sprint 3 |
| [task:#87](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/87) | Task | Display a vehicle's saved maintenance history | #31 | @emilyvlsco | Sprint 3 |
| [task:#98](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/98) | Task | Write the Sprint 3 review and open the develop-to-main release PR | -- | @TylerWard741 | Sprint 3 |
| [task:#91](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/91) | Task | Write the prototype's UI tests in TypeScript and type-check the prototype | #33 | @Mathieu2303 | Sprint 4 |
| [task:#101](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/101) | Task | Add a check_repo_clean.py wrapper so local harness runs match CI | -- | @Mathieu2303 | Sprint 4 |
| [task:#111](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/111) | Task | Fix orphaned issues #91 and #101, and link proposal section 4 for gate G8/G10 | -- | @TylerWard741 | Sprint 4 |
| [task:#112](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/112) | Task | Update course files to CPSC490 176a886 (to-word.lua, reference.docx) | -- | @TylerWard741 | Sprint 4 |
| [task:#117](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/117) | Task | Build the dashboard alerts list for Due Soon, Due Now, and Overdue services | #37 | @emilyvlsco | Sprint 4 |
| [task:#118](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/118) | Task | Show mileage window and miles remaining/past due for each dashboard alert | #37 | @emilyvlsco | Sprint 4 |
| [task:#119](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/119) | Task | Write a five-scenario end-to-end test suite for the recommendation engine | #38 | @TylerWard741 | Sprint 4 |
| [task:#120](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/120) | Task | Break down #37 and #38 into child tasks and link them in proposal section 4 | -- | @TylerWard741 | Sprint 4 |

## 5. Project Outcomes

Final project materials include this proposal, specification documents for each epic and some stories, our design documents outlining the architecture, user flow, and any graphics, and tests, all found in the GitHub repository. A final project report is also included that evaluates the progress of the group in fulfilling the goals and objectives in this proposal.

The application itself will also be built in this repository. It follows the plan outlined in the spec and design documents. Briefly, we expect a functional web application available on desktop and mobile browsers. The application will allow users to add vehicles and their service records, and modify or delete those entries afterwards. Users may attach service records either by importing from a CSV or manually inputting them. The application uses mileage and service window information sourced from respective vehicles' owner's manuals to give labeled service recommendations. Due soon and overdue service recommendations furthermore appear as alerts in the user's dashboard.

Our prototype v0 includes source code, database schema, and aforementioned service window information, all included under `prototype`. It covers the dashboard, vehicle selection, manual record entry, importing through CSV, and service recommendation labels. Labels are one of "When Convenient", "Due Soon", "Due Now", or "Overdue". These features are accessible through a frontend user interface and/or a backend API for each operation. Installation steps are:

1. Install Python (3.12), Node.js (20+)
2. Run in a shell with the working directory at the root of the repository.


```
cd prototype/web
npm ci
npm run build
cd ..
pip install -r requirements.txt
python db/init_db.py
python app.py
```

After completing the steps, open http://127.0.0.1:5000 in a browser.

## 6. Project Timeline

Work for 491 reuses work done in the prototype. Assuming prototype work is complete, remaining work is unmet requirements, tests, and hardening. Build order is presumed to be the objectives as they are, in order, mirroring build order in the prototype.
Most objectives by the end of Fall's Sprint 4 will be built to a functional degree, so hours are assumed to be a standard 10 which may contract or lengthen depending on how much is left to polish.

| Task (objective) | Milestone | Owner | Est. hours | Spring phase |
|---|---|---|---|---|
| 1.1 Vehicle selection | Signed in users can save a vehicle with make, model, year, and trim to their account. | @Mathieu2303 | 10 | Spring, Sprint 1 |
| 1.2 API | Client submits a service record and receives 201 with it saved | @TamtungOS | 10 | Spring, Sprint 1 |
| 1.3 Service History Interface | Signed in users can enter and import service history to their account | @emilyvlsco | 10 | Spring, Sprint 2 |
| 1.4 Dashboard | Users can edit vehicles, nickname, mileage, and service records on a responsive dashboard on mobile and desktop | @ready2pullallnighters | 10 | Spring, Sprint 2 |
| 1.5 Tests | Automated tests in TypeScript and Python cover vehicle selection, service history, API endpoints | @TamtungOS | 10 | Spring, Sprint 3 |
| 2.1 Recommendation Engine | Recommendation engine gives next service and due mileage for any vehicle with published intervals | @TylerWard741 | 10 | Spring, Sprint 3 |
| 2.2 Three Service Types | At least 10 well sourced vehicle models and service intervals in the vehicle database | @ready2pullallnighters | 10 | Spring, Sprint 3 |
| 2.3 Status Labels | A real vehicle in database can be assigned each of the status labels | @Mathieu2303 | 10 | Spring, Sprint 4 |
| 2.4 Dashboard Alerts | Dashboard has visible alerts and accompanying information with a vehicle whose status label is not "When Convenient" | @emilyvlsco | 10 | Spring, Sprint 4 |
| 2.5 Validate Simulated Scenarios | System produces correct results for at least 5 diverse simulated vehicle data scenarios. | @TylerWard741 | 10 | Spring, Sprint 4 |

## 7. AI Usage

AI tools were used in the proposal. Requirements were dictated by voice-to-text on iPhone using the Apple Notes application, which was copied then pasted into Claude Code. Claude highlighted worthwhile quotes of things relevant to the proposal, and sorted them under the template headings. Claude made two word corrections, changing "rotors" to “disc brakes,” and changed "avoided" to “voided”. Claude was not responsible for writing any other text in the proposal. Claude was also used for research on competitor apps. Its work was independently checked with human research on competitors from the given sources.

Additionally, after writing the original proposal draft, Grammarly was used to verify grammar while Claude was used to verify proper citations were used in writing. For example, when referencing GarageHub's feature set including its receipt importing and platform support, Claude was used to cross-check if our initial citations of [9], [13], and [14] were accurate. If we had to assign a percentage of the work done on this assignment to AI, it would be 10%.

ChatGPT was used to review grammar and clarity in Section 1.2, and to verify that the problem statements aligned with the project goals.  The problem statements were not generated by AI.

ChatGPT was used to assist with planning and documenting the dashboard and service-entry screen flow. It provided suggestions for organizing the diagram, however, the screen flow diagram was created by a team member in draw.io.  AI also assisted in converting written prose into GitHub Markdown formatting.

ChatGPT helped to search for official sources used in writing Section 4 of this proposal, as well as correct grammar and fix unclear wording. The technology stack was selected by the team independently, while ChatGPT was used to help organize the information. The proposal content was written, reviewed, and revised by a team member to align with the team's decisions and project requirements.

Claude was used to check grammar and correctness for Sections 5 and 6.

## 8. References

[1] CARFAX. CARFAX Car Care (website and FAQ). https://www.carfax.com/Service/ (accessed Oct. 4, 2026).

[2] CARFAX. CARFAX Car Care (App Store listing). https://apps.apple.com/us/app/carfax-car-care/id552472249 (accessed Oct. 4, 2026).

[3] CARFAX. CARFAX Car Care (Google Play listing). https://play.google.com/store/apps/details?id=com.carfax.mycarfax (accessed Oct. 4, 2026).

[4] Drivvo. Drivvo: vehicle and fleet management. https://www.drivvo.com/en (accessed Oct. 4, 2026).

[5] Drivvo. Drivvo - Car Expense Tracker (App Store listing). https://apps.apple.com/us/app/drivvo-car-expense-tracker/id1206041425 (accessed Oct. 4, 2026).

[6] Simply Auto. Simply Auto: Car maintenance and mileage tracker. https://simplyauto.app/ (accessed Oct. 4, 2026).

[7] Simply Auto. Simply Auto: Mileage Tracker (App Store listing). https://apps.apple.com/us/app/simply-auto-mileage-tracker/id893278325 (accessed Oct. 4, 2026).

[8] Simply Auto. Simply Auto: Car Maintenance (Google Play listing). https://play.google.com/store/apps/details?id=mrigapps.andriod.fuelcons (accessed Oct. 4, 2026).

[9] GarageHub. GarageHub (home page). https://getgaragehub.com/ (accessed Oct. 4, 2026).

[10] GarageHub. Pricing. https://getgaragehub.com/pricing (accessed Oct. 4, 2026).

[11] GarageHub. Best Car Maintenance Apps 2026: 6 Compared. https://getgaragehub.com/learn/guides/best-car-maintenance-apps/ (accessed Oct. 4, 2026).

[12] MECH AI. MECH AI (home, features, and pricing pages). https://mechai.app/ (accessed Oct. 4, 2026).

[13] GarageHub. History Import. https://getgaragehub.com/features/history-import/ (accessed Oct. 9, 2026).

[14] GarageHub. Car Maintenance Reminders. https://getgaragehub.com/features/maintenance-reminders/ (accessed Oct. 9, 2026).

[15] Pallets Projects. Flask Documentation. https://flask.palletsprojects.com/en/stable/ (accessed Nov. 1, 2026).

[16] OpenJS Foundation. Introduction to Node.js. https://nodejs.org/learn/getting-started/introduction-to-nodejs (accessed Nov. 1, 2026).
