# Project Proposal — Vehicle Maintenance Logger

**Department of Computer Science**
**CPSC 490 Undergraduate Seminar in Computer Science — Proposal for Capstone Project**

**Group 09 — Sigma Squad** · Sponsor: independent

**Authors**: Ward, Tyler (TylerWard741), Partain-Martinez, Mathieu (Mathieu2303), Mojica Arevalo, Hector Samuel (TamtungOS), Chien, Ethan (ready2pullallnighters), Velasco, Emily (emilyvlsco)
Repository: https://github.com/TylerWard741/CPSC490-G09-SigmaSquad
Date: 2026-12-20

---

## 0. Abstract

Vehicle maintenance and car servicing is essential to the reliability, safety, and efficiency of a vehicle.  Despite its importance, the process as a whole can be quite overwhelming.  Automakers provide an owner’s manual, but they do not prioritize conciseness, adaptability, and they do not account for the user's ability to interpret it or the user’s automotive knowledge. After years of operation, car owners will accumulate all kinds of receipts, invoices, and documents that detail services that were already completed. These documents need to be manually accounted for to effectively determine service requirements for a vehicle.  

To better manage vehicle maintenance records and provide the most accurate logs for car owners, the project proposed focuses on a vehicle maintenance logger. The logger will prioritize organization, adaptability, and accuracy, all while maintaining a user friendly system. Users of the maintenance logger will be able to input vehicle specifications into the system: make, model, year, and trim, as well as manually enter existing service records or import service history through CSV files. The information will be processed, organized, and used to provide logical mileage-based recommendations for future services. These recommendations will be categorized by urgency using four status labels: When Convenient, Due Soon, Due Now, and Overdue. Users will also be able to access their maintenance history and receive maintenance alerts through a responsive dashboard. Automatic mileage tracking, DIY maintenance logs, a parts finder, and climate-based recommendations are intended for future development and are not included in the scope of version one.

The following proposal will discuss in further detail, the main issue to be solved with current vehicle maintenance processes.  It will examine existing applications and propose a new system with more distinguishing features. The Vehicle Maintenance Logger aims to provide an accessible and organized approach to vehicle maintenance while helping owners make more informed servicing decisions.

## 1. Introduction

**Background for a non-car person:**

With every vehicle, there are slightly different mechanical configurations to the chassis to the engine and everything in between, like the transmission and the drive shaft and the ways that the wheels are connected and the different types of transmission and different types of brakes, like drums versus disc brakes. Every vehicle has a different configuration, and different configurations like this require different care instructions.

In the automotive world, there are several different companies who manufacture different lines of vehicles. These are referred to as manufacturers. When we discuss vehicles, and we reference who made them, we might refer to it as the "make". When a manufacturer creates a vehicle, they create a specific "model". For example, many people know the Toyota Prius. In that case, Toyota is the manufacturer and Prius is the name of the model.

If a manufacturer has a lot of success with a certain model, they will usually reproduce it again on some kind of interval, possibly yearly. Each year, the model is updated slightly with new features and improvements. Even with the same model of vehicle from the same manufacturer, differing year productions of it will require different regular maintenance and service from that of its other year models.

The manufacturers lay this all out clearly and specifically in a booklet that always comes with a new vehicle that is called the driver's manual or owner's manual. The information contained in the manuals goes over a wide range of topics, and one of the topics includes suggested regular maintenance. It usually gives a list or table showing the different services that the vehicle needs and it gives the owner a number of how many miles the vehicle will need to have its service done after. It might recommend that an oil or oil filter change for a vehicle is done every 3000 miles. The user is expected to perform that service on the vehicle at or before that mileage interval in order to keep the vehicle in proper working order.

**The case study:**

One team member's current vehicle, a 2010 Chevy Silverado, was sold to him by his grandparents. They were the original owners and from the day they bought the truck, they saved almost every record regarding the truck throughout its life. Every oil change, new tires, damage repair, and transmission fluid replacement were saved.

It was a plastic tote bin full of many papers. There are plenty of 8 1/2×11 sized papers, small receipts, pamphlets, the owner's manual, other pink and yellow receipt type papers that are odd sizes, all sorts of documents. This is very useful information to have as the buyer of the vehicle, but the amount of documentation is overwhelming. It would take a lot of dedication to sit down and read through it and use it to determine what sort of service to do next on the vehicle and at what mileage. An app that can process these records with minimal human overhead can save a lot of time.

Not having the information to make the appropriate judgment on the vehicle has its consequences. The Chevy's entire transmission had to be replaced because the fluid was so degraded. If the team member had done a transmission fluid check and flushed it sooner, then he would have saved himself plenty of money on that transmission replacement, likely avoiding it entirely.

**Why this matters:**

If one does not change their tires before the tread gets too shallow, they run the risk of losing traction while driving and can end up injuring themselves and other people. If one does not replace their brake pads before they wear too thin, they will lose their stopping power and run the risk of injuring themselves and other people. These sorts of things are more serious and should be taken more seriously.

Anything that gets skipped causes the vehicle to deteriorate in a way that it is not supposed to if the owner had been following the proper maintenance, and that deterioration will result in reduced safety for the owner, their passengers, and the other drivers around them.

The resale value of the vehicle will also go down, because people want to buy vehicles in good condition and will not pay as much for a vehicle in worse condition.

Warranties may be voided if regular maintenance that is advised by the manufacturer is not kept up with by the owner.

**The idea:**

The vehicle maintenance logger is an idea for a web app and/or mobile apps that serves as a sort of journal and reminder and logger for an individual's vehicle maintenance.

This would be valuable for so many people because the average person does not keep up with all the regular recommended services of their vehicles to begin with. It's quite a hassle to keep track of, and people don't want to consult the user manual that their car came with to determine which service is needed at which mileage, and then keep track of which services they have done and they do not have any will or desire to memorize the mileage, unless there was a convenient app that did it for them.

### 1.1 Related Work


Vehicle maintenance tracking is a crowded space. We surveyed five currently active products as well as the calendar app that many users use to keep track of maintenance. We compared them on the feature set that applies to our project such as: record keeping with support for import/export, how reminders are triggered and prioritized, AI assistance, platform coverage, and what users get with the free tier.

| Existing approach | What it does | Pros | Cons | Why ours differs |
|---|---|---|---|---|
| CARFAX Car Care [1] - [3] | Using a vehicle's VIN or plate, shows the maintenance schedule recommended by the manufacturer, displays service history by CARFAX network shops, and sends alerts for service or recalls. | Free. Almost no data entry. History can include work done by previous owners | History only populates with CARFAX partnered shop reports. | Ours will allow owners to import records including physical reports and rank upcoming service by urgency. |
| Drivvo [4],[5] | Logs fuel, expenses, income, services, and routes, sends reminders, renders reports and charts, even allows fleet management. Web, iOS, and Android support. | All three major platforms with sync features. Widespread usage. | Free tier has ads. Additional features require a paid plan. Fleet plans are subscription based. Aimed towards fleets and for-hire drivers. | No ads or paid tier. Narrower scope, created for the individual owner rather than fleets. |
| Simply Auto [6]-[8] | Logs fill ups, services, expenses, and trips. Sends reminders based on mileage or date. Automatic trip logging with GPS or Bluetooth. Receipt capture. Cloud sync. | Mileage based reminders in free tier. Automatic trip logging. Low price. | Web access, PDF receipts, ad removal with paid tier. iOS app last updated March 24, 2022. Android app last updated October 10, 2024. Legacy interface. Automatic trip logging limited to 15 trips/month. | Ours will have web access for every user regardless of paid tier status, actively maintained app on all three platforms with support for bulk import of old records. |
| GarageHub [9]-[11], [13], [14] | Maintenance log with photos and costs, parts inventory, to-fix lists, mileage based reminders, and an AI assistant that reads the user's records before replying. Batch receipt scanning with CSV import with a ranked "Up Next" list. Web, iOS, and Android. | AI answers use user's history for context. Mileage based reminders. Bulk history import with reminders ordered by urgency. | Subscription with a limited free tier of 1 vehicle, 50 service logs (imports count towards this cap), and 6 AI messages/month with a 10-entry receipt drafts cap. Only paid tier can remove these caps. Targeted towards hobby mechanics and project cars. | No entry cap, no paid tiers, labeling rule published and tested. Intervals come from manuals. |
| MECH AI [12] | AI Repair assistant. Vehicle specific chat, OBD2 reading, repair guides, wiring diagrams, and parts search. Saves garage and maintenance history | Most diagnostic potential with repair help. Web, iOS, and Android. | Free tier is limited to 3 AI messages/day. Targeted for just fixing a problem rather than vehicle maintenance. | Our project will use AI to answer questions about owner's records and schedule, supports record-keeping from repairs. |
| Calendar App | Owner estimates a date for every service and reminder. | Free, pre-installed on devices. | Owner must manually log mileage intervals to their calendar by each respective trip date. No service history. | Reminders follow tracked mileage, history lives alongside it. |

Surveying the aforementioned competing products, we primarily focused on two, Drivvo and GarageHub. Drivvo's feature set includes logging, reminders, reports, as well as support for Web, iOS, and Android [4]. GarageHub includes importing old receipts, ranking upcoming service by urgency, even answering service questions from the owner’s own service history, as well as support for Web, iOS, and Android [9], [13], [14]. Our focus is to provide users a platform they can trust and check recommendations with to maintain their own personal vehicles. 

Building off of our inspiration to create our own vehicle maintenance logger, our starting point is importing old records into a usable vehicle history. GarageHub offers this, but only the first 50 entries are free, including up to 10 drafted from receipts [13], which a vehicle with a long service history would use up quickly. GarageHub's scheduling comes from the "factory schedule" [14], however the source of its information is never shown. Ours stores every interval with a direct reference to a vehicle's respective manual. GarageHub also caps its AI messages [10] with MECH AI having its maintenance schedule locked behind a paid tier [12]. For our maintenance scheduling, the focus is for a fixed schedule provided from the manufacturer and if there is no fixed schedule then no label is used instead of a guessed one. Simply Auto does provide automatic trip detection, however it is limited to 15 trips a month with more locked behind a paid tier [6], and Drivvo shows ads without a subscription [4]. Our application is intended to be the most accessible by vehicle owners wanting to take the initiative of properly maintaining their investment by being free from ads and paid tiers.

MECH AI is another platform for vehicle maintenance, however their focus is for people who work on their own vehicles, similar to GarageHub. GarageHub supports parts inventories and build logs, and MECH AI provides wiring diagrams. As described in Section 1, our users should not have to read the manual cover to cover. They need a guided setup and straightforward answers on what is urgent and what can wait. Another implementation we look for is to provide climate-based recommendations, meaning that our platform would adjust service recommendations to the climate the vehicle is driven in. 

Finally, we seek to provide a platform that would act as a central hub for vehicle owners where record keeping, automatic mileage tracking, DIY service help, and finding parts live in one place. This could be seen as a consolidated platform combining at least two of the products above.

### 1.2 Problem Statements

**P1: Maintenance Record Management**

Vehicle maintenance records can be lengthy, disorganized, and spread across various documents. As a vehicle accumulates mileage and undergoes additional services, the amount of documentation increases. Manually accessing and organizing these records can make it difficult for vehicle owners to determine their vehicle's maintenance history and identify previously completed services.

Maintaining accurate service records is also important for financial and warranty-related purposes. According to the Federal Trade Commission (FTC), warranty providers may request documentation of previous maintenance to establish that a vehicle has been properly maintained. Insufficient documentation may result in a warranty claim being denied [17]. This demonstrates the importance of maintaining accessible and accurate records of services such as oil changes, tire rotations, brake maintenance, and inspections.

Vehicles of different makes, models, years, and trims also have different maintenance requirements. Owners managing multiple vehicles may need to maintain separate service histories and consult different manufacturer maintenance schedules. Without a centralized system, identifying relevant information may require manually reviewing multiple documents.

**P2: Determining Maintenance Requirements and Urgency**

Future vehicle services depend on previously completed services, vehicle specifications, current mileage, and manufacturer-recommended maintenance intervals. Vehicle owners may have difficulty recognizing which services require immediate attention and which services can wait. Without a clear understanding of maintenance requirements, owners may postpone necessary services.

Research demonstrates that delayed vehicle maintenance is a widespread problem. In 2017, the American Automobile Association (AAA) reported that approximately one-third of U.S. drivers skip or delay recommended vehicle maintenance or repairs. AAA also reported that approximately 64 million American drivers would be unable to cover an unexpected vehicle repair without taking on debt [18]. These findings illustrate the potential financial consequences of unexpected vehicle repairs and the importance of preventive maintenance.

A 2023 CARFAX analysis using service records and alerts from 35 million vehicles found that 29% were overdue for oil changes and 44% were overdue for tire rotations [19]. These findings demonstrate that vehicle owners frequently fall behind on routine maintenance, including services that are directly addressed by the Vehicle Maintenance Logger.

| Problem | Addressed by |
|---|---|
| P1: Maintenance Record Management | G1: Centralized Vehicle Data & Maintenance Tracking |
| P2: Determining Maintenance Requirements and Urgency | G2: Scheduled Maintenance Recommendations & Alerts |

The two existing problem statements were retained because they directly correspond to the two primary project goals. Any additional problem statements were determined to be unnecessary for version one, as the existing statements encompass both maintenance record management and scheduled maintenance recommendations.

## 2. Goals and Objectives

Features such as automatic mileage tracking, DIY maintenance logs, a parts finder, and climate-based recommendations are not part of the version one scope. We intend to implement these later as stretch goals. This will allow us to keep version one achievable this semester, it allows us to put the core value (due-next maintenance) first, and it allows us more time to research and verify how we should implement these features.

**Goal 1: Centralized Vehicle Data & Maintenance Tracking** (Epic [[epic:#27]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/27))

Enable users to identify their exact vehicle, enter or import its service history, and access accurate maintenance records across desktop and mobile browsers.

**Objectives**

**1.1.** Implement a vehicle database and selection interface that allows users to identify a vehicle by make, model, year, and trim, and save the selected vehicle to their account. ([[story:#29]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/29))

**1.2.** Implement a database schema and REST API supporting create, read, update, and delete (CRUD) operations for vehicles and service records, including service date, mileage, service type, and notes. ([[story:#30]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/30))

**1.3.** Develop an interface that allows users to enter service history manually or import existing service-history data, with imported records validated before being saved. ([[story:#31]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/31))

**1.4.** Build a responsive dashboard that displays each vehicle's maintenance history and supports vehicle and service-record management on desktop and mobile browsers. ([[story:#32]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/32))

**1.5.** Create automated tests covering vehicle selection, service-history entry and import, and maintenance-record API endpoints, with all tests passing in continuous integration (CI). ([[story:#33]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/33))

**1.6.** Implement account creation and sign-in so that users can create accounts on the app and see vehicles only on their own account. ([[story:#158]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/158))

**Goal 2: Scheduled Maintenance Recommendations & Alerts** (Epic [[epic:#28]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/28))

Provide accurate, mileage-based maintenance recommendations and clearly communicate when maintenance is urgent versus when it can be completed at the user's convenience.

**Objectives**

**2.1.** Develop a recommendation engine that uses the selected vehicle's make, model, year, trim, current mileage, and service history to calculate the next recommended service and its due mileage. ([[story:#34]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/34))

**2.2.** Support next-service recommendations for at least three common service types: oil changes, tire rotations, and brake inspections. ([[story:#35]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/35))

**2.3.** Assign and display a status label of either "When Convenient," "Due Soon," "Due Now," or "Overdue" for each applicable maintenance recommendation, using documented mileage-based rules. ([[story:#36]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/36))

**2.4.** Display dashboard alerts for services labeled Due Soon, Due Now, or Overdue, showing each service's status label, mileage window, and miles remaining or past due. ([[story:#37]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/37))

**2.5.** Validate vehicle selection, service-history processing, due-mileage calculations, and urgency labels against at least five simulated vehicle-data scenarios, with every scenario producing the expected result. ([[story:#38]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/38))

## 3. Proposed Approaches

### Proposed Approach

The team’s approach is to build the recommendation logic around the user’s exact vehicle. The user selects their make, model, year, and trim and enters or imports their service history. That gives one organized record and addresses P1. The backend will then match the vehicle to its recommended service intervals, which come from verified sources such as owner’s manuals and dealer specifications. It compares those intervals against the vehicle’s current mileage and past services to work out when each service is next due. Each recommendation gets one of four status labels, “When Convenient,” “Due Soon,” “Due Now,” or “Overdue,” based on documented mileage rules, so owners can see at a glance what needs attention now and what can wait. This addresses P2.

### Alternatives and Trade-offs

**Rule-based vs. AI-generated recommendations.** Competitors like GarageHub and MECH AI use AI to answer service questions. AI is flexible, but its answers can be hard to verify and those features are often behind a paywall. We will be choosing rules built from manufacturer specs because they are predictable, testable, and the information is free. The trade-off is that new vehicles and service types have to be added by hand.

**Selecting the status labels.** The team expanded the original two labels to four after considering what the user would need to know about an upcoming service. A service that is approaching its recommended mileage and a service that is already late both need attention, but the owner has a different decision to make in each case. The current specification uses When Convenient when the vehicle is more than 500 miles before the recommended window and Due Soon when the vehicle is within 500 miles of its start. Due Now applies from the start of the window through its end. Once the vehicle passes the end, the service becomes Overdue. [[task:#59]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/59)

**Backend framework.** The team selected Python and Flask for the backend after considering Django, FastAPI, and Express. Most of the work that the backend needs to do involves saving a vehicle, retrieving its maintenance history, or using that history to calculate the next service. With Flask, the team can use Python for both the API and the recommendation calculations. Django and FastAPI also support Python, but Flask already met the requirements agreed on for the prototype. Using Express would put the backend in JavaScript while the mileage rules are written in Python. One trade-off with Flask is that the team is responsible for checking the information received from each screen before saving it. [[task:#49]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/49)

**Database.** The prototype uses SQLite to store the vehicle catalog and the maintenance history. SQLite keeps the database in a local file, which makes it practical for team members to work with the same starting set of vehicles on separate computers. PostgreSQL and hosted databases were also considered. Both would require maintaining a database service for the team during development. SQLite is sufficient for a prototype where one user is usually entering records at a time. It only allows one write at a time, so several owners importing their maintenance histories at once would change what the team needs from the database. If the project moves to a hosted database, the saved vehicles and their service records will need to move together. [[task:#49]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/49)

**Frontend.** The team selected React, TypeScript, and Tailwind CSS for the dashboard and service-history screens. A plain HTML and JavaScript page was enough for the initial vehicle selection feature, and the current version of that page still uses TypeScript without React. For the other screens, React allows the team to reuse forms and lists. This is helpful for service history because a vehicle owner should see the same service types and record fields whether they are adding an entry or correcting one on the dashboard. TypeScript helps identify inconsistent data during development. Tailwind CSS supports the desktop and phone layouts. Maintaining a separate vehicle selection page adds some work, but both interfaces use the same backend and saved vehicles. [[task:#49]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/49)

**Hosting.** The hosting platform is still open. The local prototype gives the team a way to demonstrate vehicle selection, service history, and recommendation calculations while that decision is being made. A hosted version will need to run the web application and keep the database available between visits. For example, the records an owner enters before the application is updated should still be available after that update. Whether the host provides persistent storage for SQLite and how many owners are expected to use the service at the same time will affect the decision. The team will also need to address access to individual owners’ histories before making the prototype available as a shared application. [[task:#49]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/49)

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

The Vehicle Maintenance Logger uses a frontend, backend, and database to manage vehicle information and provide maintenance recommendations. The frontend allows users to interact with the application, while the backend processes requests and communicates with the database. [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51)

The backend uses Python and Flask to process requests from the frontend, validate vehicle and service records, and support maintenance recommendation calculations. SQLite stores vehicle information and maintenance records during prototype development. [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51)

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Figure 1 shows the paths a vehicle owner can take from the dashboard. A returning owner can select a saved vehicle and review its history. An owner adding a vehicle or entering service records goes through validation before the new information becomes part of that history. The diagram also shows where mileage entry and maintenance recommendations fit into the dashboard. [[task:#53]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/53)

![Figure 1 — Dashboard and Service Entry Screen Flow.](../docs/design/diagrams/screen-flow.png){alt="Dashboard and service-entry screen flow"}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Figure 2 shows the information exchanged with the vehicle owner. The owner supplies the vehicle, mileage, and service records and receives its maintenance history and recommendations. Version one uses no outside services for this exchange. [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51)

![Figure 2 — System Context.](../docs/design/diagrams/system-context.png){alt="System context diagram"}

Figure 3 shows how the browser, Flask backend, recommendation engine, and SQLite database work together. The prototype includes all of these parts. [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51)

![Figure 3 — High-Level Architecture.](../docs/design/diagrams/architecture.png){width=5.25in alt="High-level architecture diagram"}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Figure 4 shows how the vehicle catalog, saved vehicles, and maintenance history are related. A make can have several models, and each model can have several years and trims. When an owner saves a vehicle, their service records belong to that saved vehicle. The service_intervals table holds the documented mileage intervals used in recommendations, along with the source of each one. [[task:#52]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/52) [[task:#75]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/75) [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

![Figure 4 — Entity-Relationship Model.](../docs/design/diagrams/er-model.png){alt="Vehicle catalog, saved vehicles, service records, and service intervals"}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Figure 5 follows a next-service calculation from the dashboard to the database and back. The selected vehicle determines which maintenance schedule applies. The last recorded mileage for each service determines where its next interval begins, and the vehicle’s current mileage determines how close it is to that service. The diagram shows the return of the due mileage, distance remaining, and status to the dashboard. The prototype calculates the window and label and shows them in the dashboard alerts. [[task:#52]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/52) [[task:#76]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76) [[task:#117]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/117) [[task:#118]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/118)

![Figure 5 — Next-Service Sequence Diagram.](../docs/design/diagrams/next-service-sequence.png){alt="Sequence Diagram for next-service calculations (user → frontend → API → database, then API → engine → back)"}

### Specification and design documents

The table lists the team's specification and design documents, what each one covers, and the issues it supports.

| Document | Kind | Covers | Issues |
|-----------------------------------|------------------|---------------------------------|--------------|
| [docs/design/architecture.md](../docs/design/architecture.md) | design | system context and high-level architecture | #27, #28, #29, #30, #34, #36, #51 |
| [docs/design/screen-flow.md](../docs/design/screen-flow.md) | design | dashboard, vehicle selection, service-history entry and import | #29, #31, #32, #53 |
| [docs/design/maintenance-dashboard.md](../docs/design/maintenance-dashboard.md) | design | what the dashboard shows and does: vehicle list, service history, edit and delete, phone-width layout | #27, #32 |
| [docs/specs/vehicle-service-api.md](../docs/specs/vehicle-service-api.md) | specification | API spec that outlines our database schema and REST API implementation for Creating, Reading, Updating, and Deleting (CRUD) operations for vehicles and service records. | #30 |
| [docs/specs/recommendations-and-alerts.md](../docs/specs/recommendations-and-alerts.md) | specification | Status labels and dashboard for recommended services (epic #28) | #50, #34, #35, #36, #37, #38 |
| [docs/specs/recommendation-engine.md](../docs/specs/recommendation-engine.md) | specification | which service types the recommendation engine supports and the reference data it reads | #28, #35 |
| [docs/specs/vehicle-selection.md](../docs/specs/vehicle-selection.md) | specification | This spec covers choosing a vehicle with its make, model, year and trim, and saving it to an account. | #29 |
| [docs/specs/vehicle-data-and-tracking.md](../docs/specs/vehicle-data-and-tracking.md) | specification | Specification for epic #27: vehicle data upload and tracking, CRUD requirements, and service-history entry/import. | #27, #29, #30, #31, #49 |

### 4.5 Specifications

#### Vehicle data and tracking (epic #27)

The vehicle data and tracking specification covers the first goal of the project, keeping an owner’s maintenance records together. An owner may have several receipts for the same car, with each receipt showing a different service, date, and mileage. The user needs to be able to enter those visits over time and find all of them when the car is selected again. A catalog entry identifies the make, model, year, and trim. The vehicle saved by the owner has its own service history. This allows the same catalog entry to be used by different owners while keeping the work performed on each vehicle separate. The prototype uses a demo account while account creation and sign-in remain outside the scope of this specification. [[task:#49]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/49)

The specification groups its 24 functional requirements around three activities. The first is selecting a vehicle. The make determines which models are available, and the model and year determine which trims the owner can select. The user can save the vehicle once all four selections are complete. If the user returns to an earlier choice, the application clears any later choices that depended on it. A vehicle that has already been saved should appear in the owner’s list without being added a second time. The make and model searches also have a one-second response target on the prototype catalog, since both searches take place before the owner can finish the selection. [[task:#49]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/49)

The second activity is managing the saved data. The application needs to distinguish between a change that was saved, an entry that needs a correction, and information that could not be retrieved. For example, if a service date is invalid, the user needs to know which part of the entry to correct. If the database is temporarily unavailable, the user should be able to try again with the same vehicle selected. An empty service history is also a possible result for a newly added car. Reporting an unavailable history as empty could cause a returning owner to enter work that was already recorded. [[task:#49]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/49)

The third activity is entering service history, either one visit at a time or by importing existing records. Both methods require a service date, mileage, and service type. Notes are optional so that the owner can include details from the receipt without having to write a description for every service. Accepted records will appear under the selected vehicle after the user confirms the entry or import. An invalid entry should identify the problem before anything is added to the history. To meet the acceptance criteria for this epic, the owner needs to be able to select the correct vehicle, and the application needs to support creating, reading, updating, and deleting vehicles and their records.

#### Vehicle selection (objective 1.1)

Vehicle selection is the first part of objective 1.1 because the maintenance schedule depends on the vehicle being tracked. Two cars can have the same model name and still have different model years or trims. The selection screen starts with the available makes and displays any vehicles already saved by the user. Choosing a make narrows the list of models. Choosing a model makes the available years visible, and choosing a year makes the available trims visible. For the 2020 Toyota Camry in the prototype, the final choice is between the LE and SE trims. The owner can identify the vehicle using the information they know about their car.

The make and model lists can both be searched by entering part of a name. The search works regardless of capitalization. Filtering a list helps the user locate an option while keeping the rest of the selection intact. Changing a make or model has a different effect because previous selections may no longer describe a valid car. For example, a user who switches from a Toyota to a Honda should then see Honda models. Any Camry trim chosen earlier needs to be cleared. Save remains unavailable until the new selection is complete. The table shows what happens if the user changes cars partway through the process.

| Owner's action | Choices the page keeps | Next action available |
|---------------------------|----------------------|------------------------------------------|
| Opens Vehicle Select | No catalog choice yet | Choose a make or filter the make list. |
| Picks Toyota, then Camry | Toyota and Camry | Choose a year available for the Camry. |
| Picks 2020, then SE | Toyota, Camry, 2020, SE | Save this vehicle. |
| Changes the make to Honda before saving | Honda only | Choose a Honda model. Save is disabled again. |
| Retries after the model request fails | Honda | Reload the Honda model list. The owner can continue from that choice. |

Once the vehicle is saved, it appears in the owner’s list and remains there on a later visit. The application uses the selected trim to identify its make, model, and year. It also checks whether the user has already saved that trim. If the owner presses Save again after seeing a confirmation, the page reports that the vehicle is already on the account. If the database cannot be reached, the page keeps the choices the user made and offers Retry. This is especially important near the end of the process because a temporary failure should not require the owner to start again at the make list.

The selection specification has eleven acceptance criteria. Some concern the contents of the catalog, such as whether both 2020 Camry trims are available. Others concern what the screen actually allows, such as whether the owner can save before selecting a trim. The team checks both behaviors. The page checks use a simulated server, and the search checks use the five trims supplied with the prototype. The one-second target applies to that catalog. Performance with a larger catalog and a network connection still needs to be established before the team can make the same claim for a hosted version.

The prototype associates selections with the demo user. Saved vehicles remain available when the application is reopened using the same database. Rebuilding the demonstration database replaces the saved vehicles along with the catalog, so a fresh setup has a different purpose from an ordinary return visit. The original vehicle selection feature only allowed the user to add and list vehicles. The dashboard now also allows the owner to remove a saved vehicle. This provides a way to correct a mistaken trim selection after it has already been saved.

#### Vehicle and service-record API (objective 1.2)

Objective 1.2 covers the vehicle and service-record API used by the dashboard and service-entry screens. It allows the application to create, read, update, and delete a saved vehicle or an individual service record. When a user changes a service date, the correction needs to apply to that particular visit on that particular car. This matters when the user has more than one car, or when a single car has several records for the same type of service. The relationships in Figure 4 keep the receipt attached to the owner’s saved vehicle even if its date, mileage, or notes are corrected later. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

The specification distinguishes the vehicle’s current mileage from the mileage recorded for a past service. Current mileage describes how far the car has traveled as of the latest reading. The mileage on a service record describes how far it had traveled when that work was performed. A new vehicle can be saved before the user has a current reading. Each maintenance entry, however, requires the mileage at the time of the service. The same three service types are available for both manual entry and import. This keeps an oil change entered from a receipt in the same category as an oil change imported from a spreadsheet. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

Vehicle management and record management have different effects on the owner’s history. An owner may update the current mileage, change a nickname, or remove the saved vehicle. Removing a vehicle also removes the history attached to it. Removing one service record leaves the vehicle and its other visits in place. The owner can also retrieve a particular record to review or correct it. When the full history is requested, the application lists the records by service date, with the most recent visit first. An older receipt added later therefore appears in the position corresponding to when the maintenance took place. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

The service-record requirements cover the information the application will accept. A date must be a real calendar date and cannot be in the future. Mileage must be a whole number of zero or more, and the service type must be one the application supports. Notes may contain up to 1,000 characters. A vehicle nickname may contain up to 100. These checks apply regardless of how the record was submitted. If a user enters February 30, the application identifies the date as the problem and leaves the history as it was. If a user corrects just the date on an existing entry, the mileage, service type, and notes on that receipt should remain as originally entered. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

One of the thirteen functional requirements concerns what happens when a receipt provides a more recent odometer reading than the one saved for the vehicle. For example, if the current reading is 42,000 miles and the owner enters a service performed at 42,150 miles, saving that record also raises the current mileage to 42,150. If the owner then finds an earlier receipt from 38,000 miles, the earlier service joins the history while the current mileage stays at 42,150. The same rule applies when a service record is corrected. This allows users to enter a collection of receipts in any order without moving the current odometer reading backward. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

The order of events is also important when the owner corrects a mistake. If an oil change appears under the wrong date, the owner should be able to correct the date without creating another oil-change record. Both copies would otherwise appear in the history, and it would be unclear which one describes the actual visit. If a genuinely separate service was performed at the same visit, it can be recorded under its own service type. This preserves the distinction between correcting an existing oil change and recording a brake inspection completed by the shop on the same day. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

There are two limitations the team needs to address before expanding vehicle management. The duplicate check prevents the same user from saving two cars of the same make, model, year, and trim. This works for a repeated click on Save, but an owner could actually have two identical cars with separate mileage readings and maintenance histories. The other limitation concerns access to those records. The local prototype assumes a demo user. A version shared by several owners will need to verify which vehicles belong to each person when they view, change, or delete a record. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

#### Recommendations and alerts (epic #28)

The recommendations and alerts specification covers how the application will communicate upcoming maintenance to the owner. Version one uses the current mileage entered by the user, the vehicle’s service history, and the documented maintenance schedule. Each supported service has a recommended mileage window when the manufacturer provides an interval for that vehicle. A window can be a range or a single mileage. When the manufacturer gives one mileage, the start and end of the window have the same value. This allows the team to apply the same four status labels to both kinds of recommendation. [[task:#50]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/50)

The status depends on where the current reading falls in relation to the window. Consider a service with a recommended range from 30,000 to 31,000 miles. At 29,499 miles, the vehicle is more than 500 miles from the start and the service is When Convenient. At 29,500 miles the status becomes Due Soon. It remains Due Soon through 29,999 miles. The service is Due Now from 30,000 through 31,000 miles, including both ends of the window. At 31,001 miles it is Overdue. If the recommendation were for exactly 30,000 miles, only a reading of 30,000 would be Due Now. The next mile would already be past the recommended point. [[task:#59]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/59)

The dashboard shows Due Soon, Due Now, and Overdue services. When Convenient is calculated but left off the alert list so the user can focus on the work that is approaching or has already passed its recommended mileage. For Due Soon and Due Now, the display includes the service name, the status, the recommended window, and the number of miles remaining until the end of the window. In the example above, a car at 29,500 miles is 500 miles from the start and 1,500 miles from the end. For an overdue service, the dashboard shows how far the user has driven beyond the end. The dashboard requirements were updated to include all four labels. [[task:#115]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/115)

Each label also has a color. Overdue is red, Due Now is orange, Due Soon is yellow, and When Convenient is green. The status will appear in words wherever a label is displayed so that the owner can still distinguish the statuses when the colors are difficult to see. On a phone, the alerts should fit the width of the screen and allow the owner to scroll vertically. The service name, mileage information, and status need to remain readable together. Objective 2.5 calls for five simulated vehicle scenarios to check whether the application produces the expected results. [[task:#115]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/115)

Entering a new odometer reading replaces the previous reading and recalculates the eligible services. An owner may drive past the recommended mileage between two visits to the dashboard without having added a new service record. On the other hand, a vehicle with no recorded mileage should prompt the owner for that information. The specification also covers prompts for a missing vehicle or service history. One question that remains is how much history is sufficient when the owner has receipts for only some of the supported services. Another is what evidence the team will require when adding a new maintenance interval to the catalog. Version one covers alerts within the web application. Notifications, automatic mileage tracking, and support for multiple drivers remain outside its scope. [[task:#50]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/50)

#### Recommendation engine (objective 2.2)

The recommendation engine supports oil changes, tire rotations, and brake inspections. These services are tracked separately because each has its own maintenance interval and service history. Having the tires rotated gives the application a new mileage to use for the next tire rotation. The last oil-change mileage still comes from the most recent oil-change record. For each supported service, the engine uses the selected vehicle’s trim, the relevant history, and the current odometer reading to determine its recommended window and status. The dashboard requirements then determine which of those results are shown to the owner. [[task:#76]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76)

A service schedule and a maintenance history answer different questions. The schedule gives the team a basis for deciding when a service is recommended for a particular vehicle. The history tells the application when that owner last had the work done. A receipt might show that the user waited longer than the recommended interval between their last two oil changes. The application will still use the documented interval when calculating the next oil change. Otherwise, the owner’s delay would become the basis for the next recommendation even though the manufacturer’s schedule had not changed. [[task:#75]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/75) [[task:#76]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76)

The stored interval information includes the vehicle trim, service type, start and end mileage, and distance between repeat services. The team also records the manufacturer’s source, page, and supporting passage for the interval. If a recommendation is questioned later, the team can check the number against the publication it came from. The prototype includes documented intervals for the Toyota Camry and Corolla trims in its catalog. For the Honda Civic trims, the team has not confirmed a fixed mileage interval under Honda’s Maintenance Minder system. An owner can still save a Civic and record work performed on it, but a service without a documented interval will have no mileage-based label. [[task:#75]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/75)

For a recurring service, the engine adds the repeat interval to the last mileage recorded for that type of work. A tire rotation performed at 24,800 miles with a repeat interval of 5,000 miles gives a next recommended mileage of 29,800. A vehicle at 29,300 miles is therefore within 500 miles of that service and receives the Due Soon label. When the manufacturer gives a range, the next window retains the width of that range. Completing a service early or late can change the starting point for the next occurrence because the calculation uses the mileage at which the work was actually performed. [[task:#75]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/75) [[task:#76]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76)

The table shows how different services can have the same next recommended mileage for different reasons. The example vehicle is a Camry with 16,000 miles. Its history includes tire rotations at 5,000 and 15,000 miles and an oil change at 10,000 miles. The more recent rotation determines the next tire service. The oil change has a longer interval and reaches the same next mileage from a different receipt. No brake inspection has been recorded for this vehicle. [[task:#76]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76)

| Service | History used by the engine | Next window, miles | Label at 16,000 miles |
|--------------------|-----------------------------|-----------------------|-------------------------|
| Tire rotation | Latest rotation at 15,000 miles | 20,000–20,000 | When Convenient |
| Oil change | Oil change at 10,000 miles | 20,000–20,000 | When Convenient |
| Brake inspection | First window from zero | 5,000–5,000 | Overdue |

The brake inspection illustrates an open question about incomplete history. When a service type has no previous record, the current calculation uses the manufacturer’s first window measured from an odometer reading of zero. That explains the Overdue result in the table. An owner who bought a used car, however, may simply be missing a receipt for work that was completed before the purchase. The engine specification defines the case where history is available. The team still needs to decide how the dashboard should present a first-window result when the user cannot confirm whether that service was previously performed. [[task:#76]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76)

#### CSV import

Some owners already track their maintenance before they find this application. A typical example is someone who has kept a spreadsheet for one car since buying it, with a row for every oil change, tire rotation, and brake inspection. Entering 40 of those visits through the manual form would mean filling in the same fields 40 times. An owner facing that much typing might enter only the latest visit or give up, and either choice leaves the history incomplete. The import screen lets the owner upload the whole file at once. Figure 6 shows the steps from choosing a file to saving its records. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

![Figure 6 — CSV Import Flow.](../docs/design/diagrams/csv-import-flow.png){width=4.1in alt="CSV import flow from choosing a file, through column and row checks, to saving the valid rows"}

The file must be a CSV with three columns named service_date, mileage, and service_type. A notes column is optional. If a required column is missing, the screen names it and stops before reading any rows. Each remaining row is then checked separately. The date must be a real calendar date in YYYY-MM-DD format and cannot be in the future. The mileage must be a whole number of zero or more. The service type must match one of the three supported services, although capitalization does not matter. Notes are limited to 1,000 characters. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

| Column | Required | Accepted values | Example |
|---------------|------------|----------------------------------|---------------|
| service_date | Yes | Real date, YYYY-MM-DD, not in the future | 2026-03-02 |
| mileage | Yes | Whole number, 0 or more, no commas | 32000 |
| service_type | Yes | Oil change, Tire rotation, or Brake inspection | Oil change |
| notes | No | Up to 1,000 characters | Front pads at 6 mm |

Columns can be in any order, and extra columns are ignored. A note that contains a comma must be enclosed in double quotation marks, which spreadsheet programs add when they save a CSV file. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

Consider a file with three visits where the second one has no mileage. The column names take up the first line, so the visits are rows 2, 3, and 4. The screen reports that rows 2 and 4 are ready to import. For row 3 it shows “Mileage is required” and states that the row will not be saved. The row numbers match the line numbers in the file, so the owner can open the spreadsheet and go straight to the problem. A button then offers to import the two valid rows. Nothing is saved until the owner presses it. After that, each row is sent to the API, which checks it again, and the message for each row changes to show whether it was saved. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

The application keeps the good rows because one mistake says nothing about the rest of the file. Rejecting 40 visits over one blank cell would send the owner back to the spreadsheet with nothing to show for the upload. The trade-off is that a file can be partly saved, so the owner needs a clear result for every row. Leaving the error for row 3 on the screen after the import serves that purpose. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

The main limitation is that the import does not recognize records it has already saved. An owner who corrects row 3 and uploads the full file again will add rows 2 and 4 a second time. For now, the owner has to upload only the corrected row or delete the extra records. In CPSC 491, the team could compare each row with the vehicle’s saved records. A row with the same service type, date, and mileage as an existing record would be marked as a possible duplicate in the preview and left out unless the owner chose to include it. A warning is safer than an automatic block because the owner is the one who knows whether two similar entries are the same visit. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

#### Recommendation engine design

The engine needs three things to make a recommendation: the vehicle’s trim, its current mileage, and its service history. The trim determines which manufacturer intervals apply. The history shows the mileage at which each service was last performed. The current mileage shows how far the car has been driven since then. The work is divided into three parts. One part calculates the mileage window for a service, another compares the current mileage with that window and chooses a label, and the third runs both for each supported service. The label rule does not read the database, so the team can test it with plain numbers. Figure 7 shows the order of these steps and the points where the engine returns no result. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

![Figure 7 — Recommendation Engine Flow.](../docs/design/diagrams/engine-flow.png){width=3.2in alt="Recommendation engine flow from trim, mileage, and records to a mileage window and status label"}

Each part has a small interface, listed in the table below. The API calls only recommend, which calls the other two. The result is a set of three entries, one for each service type, with a label and the start and end of the window. All three values are empty when the engine has nothing to report. The API returns this result together with the vehicle’s service records, so the dashboard needs one request to show both. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

| Function | Input | Output | Reads the database |
|-------------------|-----------------------------|-----------------------------|-------------|
| recommend | Trim, current mileage, service records | Label, window start, and window end for each service type | Through recommended_window |
| recommended_window | Trim, service type, mileage of the last service | Window start and end, or nothing | Yes |
| label | Current mileage, window start, window end | One of the four status labels | No |

A tire rotation shows how the parts fit together. Suppose the tires were last rotated at 8,000 miles and the manufacturer’s repeat interval is 5,000 miles. The engine adds the two and gets 13,000. Toyota’s guide gives a single mileage for this service, so the window starts and ends at 13,000. A car with exactly 13,000 miles is inside the window and the label is Due Now. At 12,500 miles the same service would be Due Soon, and at 13,001 it would be Overdue. Due Now therefore lasts for only one mile on the vehicles currently in the catalog. Most owners will see a service move from Due Soon to Overdue, which makes the 500-mile warning before the window especially important. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

When a service appears in the history more than once, the engine uses the record with the highest mileage. The order in which receipts were entered does not matter. An owner can add an old receipt after a recent one without moving the next service backward. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

The application calculates the labels each time the dashboard requests a vehicle’s records and does not save them. A label depends on the current mileage, the history, and the stored interval, and any of these can change. If a saved label said Due Soon and the owner then entered a higher mileage, the saved label would be wrong until something updated it. The same problem would occur after a record was edited or deleted. Calculating the label on request removes that risk. The cost is small because the engine handles only three services for one vehicle at a time. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

The used-car case described earlier is the weakest result the engine gives. A buyer who enters 60,000 miles and no history will see all three services marked Overdue, with the brake inspection shown as 55,000 miles past due. The previous owner may have kept up with every one of them. Warning the owner is the cautious choice, since an unnecessary inspection costs less than a missed one. However, the label states something the application does not know. A better version would show “No record of this service” and ask the owner to add the last known mileage or have the car inspected. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

#### Dashboard alerts

The alert section turns the engine’s results into a short list on the dashboard. Overdue services appear first, followed by Due Now and then Due Soon. An owner who reads only the first line will see the most urgent service. Each alert gives the service name, the label in words, the mileage window, and the miles remaining or past due. Figure 8 shows how a service reaches the list or is left out of it. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

![Figure 8 — Dashboard Alert Flow.](../docs/design/diagrams/alert-flow.png){alt="Dashboard alert flow showing which status labels are displayed and in what order"}

When Convenient is calculated but not shown. It means the service is more than 500 miles away, so the owner does not need to act yet. If every service appeared all the time, the list would look much the same on a car that needs work and a car that does not. Keeping it short gives each alert more weight. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

The alerts depend on the owner entering a current mileage. Without one, the alert section does not appear, and the dashboard asks the owner to enter the mileage to see recommendations. This avoids showing an empty list that could be taken as good news. If the mileage is present but there are no service records, the alerts still appear with a prompt to add service history for better accuracy. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

The Honda Civic does not get the same protection. The team has not confirmed a fixed mileage interval for it, so the engine returns no label for any service. Once the owner enters a mileage, the dashboard says “No maintenance alerts at this time.” That is the same message a fully maintained Camry receives. A Civic owner who is long past an oil change could read it as confirmation that nothing is due, when the application has not checked anything. The dashboard should separate the two cases and tell the Civic owner that no maintenance schedule is available for the vehicle. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

#### Interval sourcing

Every recommendation starts with a mileage number, so the source of that number matters as much as the calculation. The current intervals come from Toyota’s maintenance guides for the 2020 Camry, RAV4, Highlander, and Tacoma and the 2021 Corolla [20]-[24]. They cover nine trims and three services, for a total of 27 stored intervals. Each one is saved with the address of the guide, the page, and the supporting passage. The database will not accept an interval if any of those fields is missing. Figure 9 follows an interval from the guide to the engine. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

![Figure 9 — Interval Sourcing.](../docs/design/diagrams/interval-sourcing.png){alt="Path of a service interval from the manufacturer guide through the seed data and database to the recommendation engine"}

This record matters because owners receive conflicting advice. Suppose a shop recommends an oil change every 3,000 miles while the application says 10,000. An owner has little reason to trust the application if neither number comes with an explanation. With a source, the number can be checked against the guide. The passage can also contain a condition that the number leaves out. For example, Toyota’s guide for the 2020 Camry allows 10,000 miles between oil changes only when the specified grade of oil is used [20]. It lists a 5,000-mile oil change for cars driven under special operating conditions, which the prototype does not ask about. The dashboard does not yet display the source, so today this check is available to the team and not to the owner. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

A trustworthy source should be published by the vehicle’s manufacturer and should cover the exact model and year. It should also state the interval directly, so that nobody on the team has to estimate it. Forum posts, repair shop recommendations, and answers from AI tools do not meet that standard, although they may help someone find the right document. The Civic has no stored interval for this reason. Leaving it out is better than storing a guess. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

The stored intervals leave out one part of Toyota’s schedule. The guides list tire rotation and brake inspection at 5,000 miles or 6 months, and the oil change at 10,000 miles or 12 months [20]-[24]. The prototype uses only the mileage. This mostly affects people who drive very little, such as a retiree or a student who leaves a car parked during the semester. Someone who drives 4,000 miles a year would take two and a half years to reach 10,000 miles, and the application would not call the oil change due during that time even though the 12-month limit had passed. Service records already include a date, so adding a time limit in CPSC 491 would mainly require storing the number of months and comparing it with the last service date. A service with no record would have no date to compare, so the application would need to ask the owner for one. [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)

### 4.6 Design

#### System context and architecture

The design in Figures 2 and 3 places responsibility for entering vehicle information with the owner. For the first version, the user will select the vehicle, enter the current mileage, and enter or import the records they already have. This keeps the maintenance history useful even when a repair shop does not share records with the application. It also means the recommendations depend on the information the owner supplies. A receipt can establish that an oil change took place at a certain mileage, but the application will still need a current reading to determine how close the car is to the next one. [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51)

One reason for using mileage is that two owners can have the same car and very different driving habits. An owner who uses a car for a long commute may reach the next rotation several months before someone who only drives on weekends. Both vehicles can use the same documented interval, while their service records and odometer readings give them different recommendations. The owner enters the mileage whenever there is a new reading to report. Since version one does not automatically track driving, the status shown applies to the most recent mileage the owner has entered or recorded through a service visit. [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51)

The team chose to keep the maintenance calculations on the backend. A user may record work from a desktop browser and check the same car later on a phone. Both views should use the same interval, the same history, and the same rules for assigning a label. The browser is responsible for displaying the selected vehicle and accepting the owner’s input. The backend is responsible for checking the information and retrieving the records used in the calculation. With one set of rules for all screens, changing the layout of the dashboard does not require changing the way a service becomes Due Soon or Overdue. [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51)

The same design applies to data entered by different methods. A user who imports an oil-change record and a user who enters the same information manually should end up with equivalent entries in their maintenance histories. Both records need a valid date, mileage, and supported service type. Both belong to the vehicle selected at the time of entry. Keeping the backend responsible for storage allows the dashboard to display the records together in date order regardless of where they came from. This supports the project’s goal of giving the owner one history that can include work completed by different shops or by the owner. [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51)

The architecture document records the team decisions and the project work that supports them. The stack agreed on in November established which tools would be used for the browser interface, the backend, and the prototype database. The objectives establish what those parts need to accomplish. The database and service-history work now provide a working base for the recommendation features, including the dashboard alerts. Hosting, access to individual accounts, and sources for additional maintenance schedules are still open decisions. A possible AI feature for answering questions about the owner’s records would also need a separate design. Automatic mileage tracking, a parts finder, separate DIY logs, and climate-based recommendations are outside the first version. [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51)

#### Dashboard and service-entry screen flow

The screen flow in Figure 1 supports two common visits to the application. The first is when an owner is setting up a car for the first time. The user goes from the dashboard to vehicle selection, adds the make, model, year, and trim, and saves the car after the selection is complete. The second is a return visit, when the owner already has the car saved and needs to add a service or check the mileage. In that case, selecting the existing vehicle takes the user to the information for that car without repeating the original setup. These paths support vehicle selection under objective 1.1 and access to saved maintenance history under objective 1.4. [[task:#53]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/53)

From the service-history screen, the owner can either enter one visit or import several records. Manual entry is intended for a receipt or service the user wants to record individually. The user enters the date and mileage, chooses the type of service, and can include notes about the work. Import is intended for an owner who already has multiple records in a spreadsheet. Both paths use the selected car and lead back to its history. The owner should be able to see the accepted visits alongside records that were already there. That final step allows the user to check that the right service was added to the right vehicle. [[task:#53]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/53)

The validation steps in the flow address mistakes before they become part of the saved history. If a new vehicle selection is incomplete, the owner finishes the selection before it is added to the dashboard. If a service date is invalid or the mileage is missing, the application identifies the problem with the entry. For an imported file, the message also needs to identify the affected row so the user can find it among the other receipts. Successful rows can be confirmed and saved. The owner should be able to tell which visits are in the history and which still need attention before trying the import again. [[task:#53]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/53)

Current mileage provides a separate path from service entry. An owner may drive several hundred miles after the last oil change without having any new maintenance to record. Updating the odometer gives the application what it needs to recalculate how far the car is from the next service. The dashboard uses the vehicle, history, and current reading to identify upcoming work. The maintenance status then indicates how close the owner is to the recommended window. Vehicle selection, manual entry, import, the history dashboard, and the dashboard alerts have been implemented. [[task:#53]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/53) [[task:#117]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/117) [[task:#118]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/118)

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

#### Maintenance dashboard

The maintenance dashboard allows the user to review work that has already been performed on a saved vehicle. When the owner selects a car from the list, the dashboard displays that vehicle’s service records with the newest service date first. This ordering matters when an owner enters older receipts after adding a recent visit. An oil change from March belongs below an inspection from June even if the March receipt was entered last. Figure 10 shows how the owner moves from the vehicle list to the selected history and which changes can be made from each part of the dashboard. [[task:#77]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/77)

![Figure 10 — Maintenance Dashboard Flow.](../docs/design/diagrams/maintenance-dashboard.png){alt="Maintenance dashboard flow for selecting a saved vehicle and managing its history"}

The design covers seven actions. The first three are listing the saved vehicles, selecting one, and displaying its records in date order. The remaining actions allow the owner to edit or remove a service record, delete a vehicle, or update its nickname or mileage. Editing a nickname makes a car easier to recognize in the list. Updating its mileage affects the maintenance calculation, so the new reading also needs to be reflected when the user returns to the history. The prototype supports current mileage and the record-management actions. The backend and the dashboard both support nickname changes. [[task:#77]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/77) [[task:#79]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/79) [[task:#125]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/125)

When correcting a service record, the user should be able to change the field that was entered incorrectly and see the updated visit in the history. If the service date changes, the entry may move to another position in the list. The notes and any other fields the user did not edit should stay with that receipt. If the owner cancels, the original record should remain visible. A rejected change also needs to be clear to the user so they can correct the entry before leaving the page. These behaviors matter when an owner relies on the history to tell a shop which services have already been performed. [[task:#79]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/79)

Deleting a record and deleting a vehicle have different consequences. Removing an incorrect receipt should leave the rest of the vehicle’s service history available. Removing the saved vehicle also removes the records attached to that car. The dashboard requests confirmation before deleting and updates the vehicle list or history after the change. If the last receipt is removed, the owner should see that the vehicle now has an empty history. If the database is temporarily unavailable, the dashboard should report that the history could not be loaded and provide a way to retry. Otherwise, the owner could mistake a storage problem for a loss of service records. [[task:#77]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/77) [[task:#79]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/79)

The dashboard also needs to be usable at phone width. On a desktop, the service date, mileage, service type, notes, and actions can be placed across one row. On a phone, a long note can take up most of that width before the owner reaches the controls. The prototype stacks the fields for each visit so that the user can scroll vertically and still see which record an Edit or Delete button belongs to. The design requires readable text and controls large enough to tap. The team has tested particular screen widths and button sizes during development, while the final dimensions for the project remain open. [[task:#78]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/78)

The dashboard work for objective 1.4 mainly concerns the records the owner can already see and manage. The recommendations and alerts specification covers prompts for missing information and the additional display of upcoming services. An owner can currently choose a saved car, correct a receipt, and see the revised history on a phone. Showing the next recommended service together with its window and the miles remaining or overdue is a separate part of the dashboard. This distinction matters for a vehicle that has a complete history but no documented interval for one of its service types. The owner can still manage the history even when the application cannot give a recommendation for that service. [[task:#117]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/117) [[task:#118]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/118)

### 4.7 Implementation

The current prototype runs as a local web application. A team member can start it using the setup instructions in the prototype README and open the dashboard in a browser. The initial setup provides a sample owner, the vehicle catalog, and the supported service types. Once the owner saves a vehicle and enters a visit, the records remain available when the application is closed and opened again using the same database. The team can also rebuild the database to start a demonstration with a fresh set of vehicles. Rebuilding replaces any records from the previous demonstration, so it is only needed for a fresh setup or a change to the database structure. [[task:#63]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/63)

The catalog includes Toyota Camry, Corolla, RAV4, Highlander, and Tacoma trims and Honda Civic trims. This gives the team examples of vehicles with documented service intervals as well as vehicles for which a fixed interval has not been confirmed. The owner can save any of the available trims and attach service records to them. A Camry can be used to demonstrate a recommendation calculated from its service history and a documented interval. A Civic can be used to demonstrate the case where the history is available but the application does not have enough reference data to recommend a particular mileage. Both cases are part of the prototype because a missing schedule should not prevent the owner from recording maintenance. [[task:#63]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/63) [[task:#75]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/75) [[task:#76]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76)

The RAV4, Highlander, and Tacoma trims were added to the catalog later in the project, each sourced from its own 2020 Toyota warranty and maintenance guide rather than reused from the Camry's [[task:#139]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/139). All three share the Camry and Corolla's normal Toyota schedule of a tire rotation and a brake inspection every 5,000 miles, but each guide states its own oil-change condition: the RAV4's interval is 10,000 miles only if 0W-16 oil is used, while the Highlander and Tacoma both require 0W-20. The team records the exact page and quoted condition for every one of these numbers, so a reviewer can check a recommendation against the manufacturer's own document rather than trusting the team's transcription of it.

Vehicle selection was the first part of the prototype that connected a browser screen to the saved data. The page loads the makes, narrows the available choices as the user selects a model and year, and saves the completed trim selection to the demo account. A user can reopen the page and see the vehicle they selected on an earlier visit. Trying the same selection again produces an already-saved message and leaves one vehicle in the list. The selection page still uses plain TypeScript, while the service-entry and dashboard screens use React. The same saved vehicles are available to all of those screens.

The next part of the implementation added service records and the ability to make changes to both vehicles and individual visits. When the owner submits a record, the application checks the information, associates the service with the selected car, and raises the current mileage if the receipt contains a higher reading. A correction to the service date changes that record’s place in the history as needed. Removing the record leaves the rest of the vehicle’s information available. The team also checks what happens if a requested vehicle no longer exists or the database cannot be reached, since neither case should appear to the user as a successful change. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

The backend exposes this behavior as a small set of REST routes rather than one endpoint per screen, so the same route serves both the manual-entry form and the CSV importer. `GET /makes`, `/makes/<id>/models`, `/models/<id>/years`, and `/models/<id>/years/<year>/trims` walk the catalog one level at a time, the same path both the make/model search boxes and the CSV importer's own trim lookup use. `GET` and `POST /users/<id>/vehicles` list and save a user's saved cars; `GET`, `PATCH`, and `DELETE /vehicles/<id>` read, update, or remove one of them. `GET /service-types` lists the three supported services. `GET` and `POST /vehicles/<id>/service-records` list and create a visit; `GET`, `PATCH`, and `DELETE /service-records/<id>` act on one record directly. Keeping the surface this small meant the dashboard, the manual-entry form, and the CSV importer could all be built against the same contract, and a change to how a record is validated only needs to happen once. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

The manual-entry form and the import screen support different amounts of existing history. An owner entering one visit can choose the service, provide the date and mileage, and add notes before saving. An owner with several visits already in a spreadsheet can import a CSV file. The application checks each row against the same requirements used for manual entry and lists the results for the owner to review. Service names in the file are matched to the supported service types. This allows an oil change imported from an older spreadsheet to appear alongside an oil change the owner entered by hand after a more recent visit. [[task:#85]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/85) [[task:#86]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/86) [[task:#87]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/87)

An import can contain a mixture of complete and incomplete receipts. For example, a file might contain an oil change at 42,150 miles, a brake inspection with the mileage missing, and a tire rotation at 42,410 miles. The preview should identify the missing mileage on the inspection and allow the owner to confirm the two complete visits. Once the application reports which entries were saved, the owner can supply the corrected inspection separately. This matters because asking the user to submit the entire file again could cause entries that were already accepted to be added a second time. The history list gives the owner a way to check the result against the original spreadsheet. [[task:#86]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/86) [[task:#87]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/87)

The dashboard brings the vehicle list, current mileage, and service records together. Switching from one vehicle to another reloads the information for the newly selected car. If the first car takes longer to load, its records should not appear under the name of the car the owner selected afterward. Once the correct history is visible, the user can update a service record, remove a mistaken entry, or delete a saved vehicle. After a successful change, the dashboard shows the revised history. The same operations are available in the desktop table and the phone layout. [[task:#77]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/77) [[task:#78]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/78) [[task:#79]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/79)

The prototype calculates a service window using the selected vehicle, the last mileage recorded for that service type, and its documented repeat interval. It then compares the current odometer reading with that window to apply the appropriate label. The four statuses give the team specific cases to check, including a reading exactly 500 miles before the window, a reading at the end of the window, and a reading one mile past the end. A change to current mileage can move the service from one status to another even though the maintenance record itself has stayed the same. The owner does not need to create another receipt just to report additional driving. [[task:#72]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/72) [[task:#73]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/73) [[task:#75]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/75) [[task:#76]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76)

The dashboard already accepts a new odometer reading and prompts for missing information. A car can have more than one oil-change record, and each of those visits should remain visible as part of its history. The alert list has a different purpose. It uses the applicable history to show the next oil change once, along with the service window and the distance remaining or overdue. The work on labels and mileage calculations provides the values needed for that display. Tasks #117 and #118 covered presenting the service alerts and mileage details together on the dashboard. [[task:#73]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/73) [[task:#74]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/74) [[task:#76]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/76) [[task:#117]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/117) [[task:#118]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/118)

Figure 11 shows an added 2020 Toyota Camry LE at 9,600 miles with a single brake inspection done at 9,000 miles. Toyota's recommendation for a tire rotation is at 5,000 miles and since none is recorded, it shows it is 4,600 miles past due. An oil change is due at 10,000 miles which is 400 miles away and gives a "Due Soon" warning since it is inside the 500-mile limit. The next brake inspection is due at 14,000 so it's labeled "When Convenient" and isn't shown in the list. "Overdue" labels come first so the vehicle owner sees the most urgent services first.
[[task:#171]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/171)

![Figure 11 — Dashboard Alerts in the Prototype.](../docs/design/diagrams/dashboard-alerts.png){alt="Dashboard showing an overdue tire rotation and an oil change due soon"}

Figure 12 shows a file with three visits, where the second visit is missing its mileage. The row numbers correctly match the lines in the file and the column names are line 1. The other two rows have been loaded and can be imported but nothing is saved until the owner presses the button. [[task:#171]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/171)

![Figure 12 — CSV Import with One Invalid Row.](../docs/design/diagrams/csv-import-screen.png){alt="CSV import screen showing two valid rows and one row with a missing mileage"}

The team has automated checks for vehicle selection, manual entry, import, the service-record API, and the dashboard. The storage checks cover creating a record, retrieving it on a later request, correcting it, and deleting it. The page checks cover what the user sees after those actions, including the saved vehicle list, the order of service history, and the messages shown when an entry is invalid. Separate checks cover the manufacturer intervals and the status at the boundaries of each service window. The project runs these checks when changes are submitted for review so that the team can identify a change that affects an existing feature. [[task:#81]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/81)

The mobile dashboard checks cover whether the page fits common phone widths, whether a long nickname or service note forces the user to scroll sideways, and whether the visible controls are large enough to tap. The checks also cover the change back to a table on wider screens. A layout that works with a short oil-change entry may behave differently when a user enters several lines from a shop receipt. Using both short and long records gives the team a more useful check of how the dashboard will display an owner’s actual maintenance history. [[task:#78]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/78)

The team can check the calculation and the dashboard display separately before testing them together. For a vehicle with a known interval, entering a reading exactly at the recommended mileage should produce Due Now. Raising the reading by one mile beyond the end of that window should produce Overdue. The history should still contain the same visit with the same date and service mileage in both cases. The same example can check whether the owner sees the service name, the correct status, and the distance past the window. This ties the display back to a result the team can verify from the saved information.

The remaining implementation work includes the prototype's UI tests in TypeScript and type-checking the prototype [[task:#91]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/91). Nickname editing on the dashboard is also complete [[task:#125]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/125). The five simulated vehicle scenarios specified in objective 2.5 are now automated tests. They cover a new Camry with no history, a Camry with a full history, a Corolla that is overdue on every service, a Civic with no stored interval, and a Camry with no mileage entered. Each one checks the window and label the engine returns. [[task:#119]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/119)

The five scenarios check the recommendation engine's own calculation directly, and for a service type that already has a logged record, they also check the same live dashboard endpoint the frontend actually calls and confirm the two agree. They do not yet check that live endpoint for a service type with zero logged history, because the endpoint only labels a record that already exists. The engine's own calculation can still recommend a first service by counting from mile zero, but no route surfaces that recommendation to the dashboard today, so a brand-new vehicle with no service history sees no live recommendation yet. This is a known gap in the prototype, and the test suite pins it down directly as a documented limitation rather than leaving it unstated. [[task:#119]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/119)

### 4.8 Documentation and Process Work

> _The paragraphs below were drafted by Claude from each issue's own title, grouped by sprint, as plain factual sentences rather than original writing, per the team's agreed method for finishing process-table content under deadline pressure (Dec 19). Re-read before the final submission and put them in the team's own words._

Alongside building the prototype, the team filed and completed issues to write the proposal itself, keep the GitHub board and the document in sync with each other, and run the sprint ritual (reviews and releases). The previous subsections cover the prototype's design and implementation; this one covers that supporting work.

In Sprint 1 the team wrote the proposal's early sections and set up the repository: section 2 Goals and Objectives [[task:#5]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/5), the section 1.1 Related Work comparison [[task:#6]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/6), section 1.2 Problem Statements [[task:#7]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/7), a rework of the Abstract and Introduction [[task:#8]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/8), and the AI Usage and References sections [[task:#9]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/9). The team also filled in the proposal's header fields and listed the Sprint 1 issues in this section [[task:#10]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/10), replaced develop's template README with the real project README [[task:#11]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/11), reviewed and merged the instructor's own pull requests into develop [[task:#12]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/12), added the three required board views and put every issue on the board [[task:#14]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/14), wrote the Sprint 1 review [[task:#15]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/15), archived the initial HW4 draft in the repository for the team to refine [[task:#19]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/19), converted the proposal's issue references to typed links [[task:#44]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/44), and merged develop into main at the Sprint 1 boundary [[task:#46]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/46).

In Sprint 2 the team filled out the development plan [[task:#13]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/13), wrote section 3 Proposed Approaches [[task:#16]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/16) and the original section 4 [[task:#17]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/17), and wrote the specifications for epic #27 [[task:#49]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/49) and epic #28 [[task:#50]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/50). The team drew the architecture and system-context diagrams [[task:#51]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/51), the ER and next-service sequence diagrams [[task:#52]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/52), and the dashboard and entry screen flow [[task:#53]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/53), and built the prototype's starting skeleton and smoke run [[task:#54]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/54). The team kept this section current [[task:#55]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/55) [[task:#57]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/57), wrote the Sprint 2 review and opened its release pull request [[task:#56]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/56), and changed Objective 2.3 from two status labels to the four the team actually uses [[task:#59]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/59).

In Sprint 3 the team kept this section current with the sprint's new task rows [[task:#80]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/80), added a reminder about moving board cards as work happens to the shared CLAUDE.md [[task:#83]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/83), and wrote the Sprint 3 review and opened the develop-to-main release pull request [[task:#98]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/98).

In Sprint 4 the team found and fixed two issues that had been filed without a parent connecting them to the chain the proposal and board are checked against [[task:#111]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/111), added a `check_repo_clean.py` wrapper so local harness runs match CI by excluding `node_modules` [[task:#101]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/101), wrote sections 5 and 6 (Project Outcomes and the Project Timeline) [[task:#18]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/18), and separately brought the repository's course files (the Word-export filter and reference document) up to date with the instructor's own repository [[task:#112]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/112). The team also listed the epic #27 specification in this section's document index [[task:#106]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/106), synced Objective 2.4's wording to the four-label system and filled in acceptance criteria for three stories [[task:#115]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/115), broke two of those stories into the child tasks that built them [[task:#120]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/120), converted this file's citations to the double-bracket format the instructor's own guide uses [[task:#126]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/126), filed the task that turned the specifications and design documents into section 3 and 4 prose [[task:#122]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/122), and moved epic and story citations out of sections 3 and 4 [[task:#135]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/135). The team expanded the vehicle catalog for the Sprint 4 demo [[bug:#139]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/139), fixed a gap in the prototype's own test instructions [[bug:#141]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/141), wrote the Sprint 4 review [[task:#137]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/137), kept this section's rows current as each of those issues was filed [[task:#129]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/129) [[task:#144]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/144), fixed a citation that a later merge had dropped along with a stale fact it had introduced [[task:#169]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/169), added two prototype screenshots to close the professor's own count of this section [[task:#171]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/171), and added real implementation detail (the RAV4/Highlander/Tacoma interval sources, the REST API surface, and a documented gap in the live recommendation endpoint) to close the remaining page-count gap [[task:#174]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/174).

Following the professor's written feedback on the Nov 29 Preview paper, the team filed nine revision tasks covering the sections and figures that needed the most work before the Final paper: the Introduction [[task:#146]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/146), the Abstract [[task:#147]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/147), the Problem Statements [[task:#148]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/148), Project Outcomes [[task:#149]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/149), the Timeline [[task:#150]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/150), the architecture and ER diagrams [[task:#151]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/151) [[task:#152]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/152), Related Work and section 7's authorship statement [[task:#153]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/153), and the remaining section 4 specifications [[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154), together with the task that linked all nine from this section [[task:#155]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/155). [[task:#162]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/162) replaced that table-row approach, and the one before it, with the paragraphs above.

## 5. Project Outcomes

The application itself is being built in this repository. It follows the plan outlined in the spec and design documents. The prototype includes a functional web application currently available on localhost, with plans to use hosting to make it available generally on desktop and mobile. The application allows users to add vehicles and their service records, and modify or delete those entries afterwards. Users may attach service records either by importing from a CSV or manually inputting them. The application uses mileage and service window information sourced from respective vehicles' owner's manuals to give labeled service recommendations. Furthermore, service recommendations "Due Soon", "Due Now", and "Overdue" appear as alerts in the user's dashboard.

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

Repository: https://github.com/TylerWard741/CPSC490-G09-SigmaSquad

In the next semester, we will complete the final project. By then, we intend to have all objectives' (1.1-1.6, 2.1-2.5) acceptance criteria and all tests passing. Compared to the prototype, we intend to add user accounts and resolve Civic's lack of service intervals by supporting no-fixed schedules. We will also make decisions on which of our stretch goals are worth proceeding with. The app will be available by hosting on both mobile and desktop. Finally, we will produce a final project report that evaluates the progress of the group in fulfilling the goals and objectives in this proposal.

### Testing and results

```
cd prototype
python -m pytest tests
npm test
```

| Suite | Passed |
|---|---|
| Backend API and recommendation logic (pytest) | 200 / 200 |
| Frontend UI (node --test) | 95 / 95 |
| Five simulated vehicle scenarios (objective 2.5) | 5 / 5 |
| CSV import | 9 / 9 |
| Make and model filtering responds within 1 second | 2 / 2 |

### User manual

1. Open the app in the browser, refer to the above setup instructions
2. You start on the add a vehicle page, otherwise, press the "Add a vehicle" link
3. Pick vehicle details, then press Save
4. Go back to dashboard by the dashboard link
5. Click on the newly added vehicle
6. Click the vehicle, enter current mileage, then press save mileage
7. On the vehicle, manually add a service history by specifying date, mileage, service, then press save service record
8. Read the labels

## 6. Project Timeline

Work for 491 reuses work done in the prototype. Assuming prototype work is complete, remaining work is unmet requirements, tests, and hardening. Build order is presumed to be the objectives as they are, in order, mirroring build order in the prototype.
Hours are derived from the story points of the objectives. Each story point counts for 2 hours.

| Task (objective) | Milestone | Owner | Est. hours | Spring phase |
|---|---|---|---|---|
| 1.1 Vehicle selection | Signed in users can save a vehicle with make, model, year, and trim to their account. | @Mathieu2303 | 10 | Spring, Sprint 1 |
| 1.2 API | Client submits a service record and receives 201 with it saved | @TamtungOS | 10 | Spring, Sprint 1 |
| 1.3 Service History Interface | Signed in users can enter and import service history to their account | @emilyvlsco | 10 | Spring, Sprint 2 |
| 1.4 Dashboard | Users can edit vehicles, nickname, mileage, and service records on a responsive dashboard on mobile and desktop | @ready2pullallnighters | 10 | Spring, Sprint 2 |
| 1.5 Tests | Automated tests in TypeScript and Python cover vehicle selection, service history, API endpoints | @TamtungOS | 6 | Spring, Sprint 3 |
| 1.6 Accounts and sign-in | Users can create accounts on the app and see vehicles only on their account | @ready2pullallnighters | 10 | Spring, Sprint 1 |
| 2.1 Recommendation Engine | Recommendation engine gives next service and due mileage for any vehicle with published intervals | @TylerWard741 | 10 | Spring, Sprint 3 |
| 2.2 Three Service Types | Every vehicle has service intervals for all of the three service types in the vehicle database or marked as having no fixed schedule | @ready2pullallnighters | 6 | Spring, Sprint 3 |
| 2.3 Status Labels | A real vehicle in database can be assigned each of the status labels | @Mathieu2303 | 6 | Spring, Sprint 4 |
| 2.4 Dashboard Alerts | Dashboard has visible alerts and accompanying information with a vehicle whose status label is not "When Convenient" | @emilyvlsco | 6 | Spring, Sprint 4 |
| 2.5 Validate Simulated Scenarios | System produces correct results for at least 5 diverse simulated vehicle data scenarios. | @TylerWard741 | 6 | Spring, Sprint 4 |

### Dependencies

Objectives depend on other features, below is a dependency graph.

- 1.6 Accounts and sign-in → 1.1 Vehicle selection, 1.3 Service History Interface
- 1.2 API → 1.3 Service History Interface, 1.4 Dashboard
- 1.1 Vehicle selection → 1.3 Service History Interface, 2.1 Recommendation Engine
- 2.2 Three Service Types → 2.1 Recommendation Engine → 2.3 Status Labels → 2.4 Dashboard Alerts
- 1.4 Dashboard → 2.4 Dashboard Alerts
- 1.1–1.4 → 1.5 Tests
- 2.1–2.4 → 2.5 Validate Simulated Scenarios

### Risks

- Honda Civic has no mileage-based service intervals, and instead uses Maintenance Minder. Without having status labels, app would silently fail to deliver on an advertised purpose for Civic owners. We should support a mechanism for a vehicle having no fixed schedule.

### Stretch features

- **Automatic mileage tracking.** The app keeps track of mileage without the owner having to manually add it in.
- **DIY maintenance logs.** Include who did it, cost, and parts, and whether the service record was self-done.
- **Parts finder.** Use the known vehicle information to filter parts for the user

## 7. AI Usage

**Section authorship.** The list below is compiled from the repository's commit history and section tasks.

- Abstract: Ethan Chien ([[task:#8]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/8)), revised by Emily Velasco ([[task:#147]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/147))
- Section 1, Introduction: Ethan Chien ([[task:#8]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/8)), revised by Tyler Ward ([[task:#146]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/146))
- Section 1.1, Related Work: Hector Mojica Arevalo ([[task:#6]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/6), [[task:#153]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/153))
- Section 1.2, Problem Statements: Emily Velasco ([[task:#7]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/7))
- Section 2, Goals and Objectives: Mathieu Partain-Martinez, revised by Tyler Ward ([[task:#5]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/5))
- Section 3, Proposed Approaches: first draft by Emily Velasco and Mathieu Partain-Martinez ([[task:#16]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/16)); current prose by Hector Mojica Arevalo ([[task:#122]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/122))
- Sections 4.1–4.3, Environment, Tools, and Skills: Emily Velasco ([[task:#17]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/17))
- Sections 4.4–4.7, Architecture, Specifications, Design, and Implementation: Hector Mojica Arevalo ([[task:#122]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/122)), revised by Mathieu Partain-Martinez ([[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154)); Figures 3–9 by Mathieu Partain-Martinez ([[task:#154]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/154))
- Section 4 tables and specification index: Tyler Ward
- Sections 5 and 6, Project Outcomes and Timeline: Ethan Chien ([[task:#18]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/18))
- Sections 7 and 8, AI Usage and References: Hector Mojica Arevalo and Emily Velasco ([[task:#9]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/9))
- Initial proposal draft and header: Tyler Ward ([[task:#19]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/19))

**How each section was drafted and revised**

The entries for Tyler, Ethan, and Emily were compiled with Claude from the AI-use notes in their pull requests, and Mathieu's entry was edited with Claude.

- **Tyler (Section 4 tables, Section 2 revisions).** Claude drafted the Section 4 table rows and made citation and formatting edits. Exceptions: Claude drafted the wording of Objectives 2.3 and 2.4 from the team's spec, and the Section 4 work-item paragraphs. Tyler approved the objective wording.
- **Ethan (Sections 1, 5, and 6).** No AI was used on the original Section 1 text. Ethan wrote Sections 5 and 6, and Claude reviewed the drafts for missing content, accuracy, and grammar. Exceptions: Claude calculated the timeline hours, listed dependencies, and added test results and commands.
- **Emily (Abstract revision, Sections 1.2, 3, and 4.1–4.3).** No AI was used on the abstract revision. ChatGPT helped with grammar, formatting, outlining Section 4, and finding sources. Emily wrote and reviewed the text.
- **Mathieu (Section 2; Section 4.4 diagrams; Section 4.5 additions).** Mathieu used Claude to brainstorm and organize ideas for the goals and objectives, then wrote the Section 2 text himself. Claude checked grammar, unclear wording, and issue links. The diagrams were created with Claude's assistance: Claude drafted them in Mermaid, and Mathieu checked them. Exceptions: see the Section 4.5 note at the end of this section.
- **Hector (Sections 1.1, 3, 4.4–4.7, and 7).** Claude assisted with outlines and bullet points for §3 and §4.4–4.7, based on the team's specs and code ([[task:#122]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/122)). Claude also gave bullet points on how we differ from GarageHub for §1.1 ([[task:#153]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/153)). Hector then wrote §1.1, §3 and §4.4–4.7 prose from those notes. Claude cross-checked Hector's drafts against the repository, and the GarageHub claims against its website. Claude and Grammarly were used for grammar and citation checking. After receiving feedback, §1.1 now names a specific technical gap, and §7 has the authorship list ([[task:#153]](https://github.com/TylerWard741/CPSC490-G09-SigmaSquad/issues/153)). Teammates reviewed Hector's work through pull requests.

  Exceptions (text Claude changed or wrote directly):

  - Converted two §4.4 paragraphs from future to present tense.
  - Corrected the status-label wording in one §3 sentence.
  - Added missing issue links.
  - Compiled the authorship list, and drafted the entries for Tyler, Ethan and Emily and the edits to Mathieu's, from PR records and disclosures.

AI tools were used in the proposal. Requirements were dictated by voice-to-text on iPhone using the Apple Notes application, which was copied then pasted into Claude Code. Claude highlighted worthwhile quotes of things relevant to the proposal, and sorted them under the template headings. Claude made two word corrections, changing "rotors" to “disc brakes,” and changed "avoided" to “voided”. Claude was not responsible for writing any other text in the original draft. Claude was also used for research on competitor apps. Its work was independently checked with human research on competitors from the given sources.

Additionally, after writing the original proposal draft, Grammarly was used to verify grammar while Claude was used to verify proper citations were used in writing. For example, when referencing GarageHub's feature set including its receipt importing and platform support, Claude was used to cross-check if our initial citations of [9], [13], and [14] were accurate. If we had to assign a percentage of the work done on this assignment to AI, it would be 10%.

ChatGPT was used to review grammar and clarity in Section 1.2, and to verify that the problem statements aligned with the project goals.  The problem statements were not generated by AI.

ChatGPT was used to assist with planning and documenting the dashboard and service-entry screen flow. It provided suggestions for organizing the diagram, however, the screen flow diagram was created by a team member in draw.io.  AI also assisted in converting written prose into GitHub Markdown formatting.

ChatGPT helped to search for official sources used in writing Section 4 of this proposal, as well as correct grammar and fix unclear wording. The technology stack was selected by the team independently, while ChatGPT was used to help organize the information. Apart from the subsections named below, the Section 4 content was written, reviewed, and revised by a team member to align with the team's decisions and project requirements.

Claude was used to check grammar and correctness for Sections 5 and 6.

AI tools assisted with drafting four subsections of Section 4.5: CSV import, recommendation engine design, dashboard alerts, and interval sourcing. Claude prepared notes from the prototype code, checked the draft against the code and the Toyota guides, and revised it. Claude also corrected statements in Sections 4.4 to 4.7 that no longer matched the prototype, and generated Figures 3 through 9.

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

[10] GarageHub. Pricing. https://getgaragehub.com/pricing (accessed Dec. 19, 2026).

[11] GarageHub. Best Car Maintenance Apps 2026: 6 Compared. https://getgaragehub.com/learn/guides/best-car-maintenance-apps/ (accessed Oct. 4, 2026).

[12] MECH AI. MECH AI (home, features, and pricing pages). https://mechai.app/ (accessed Oct. 4, 2026).

[13] GarageHub. History Import. https://getgaragehub.com/features/history-import/ (accessed Dec. 19, 2026).

[14] GarageHub. Car Maintenance Reminders. https://getgaragehub.com/features/maintenance-reminders/ (accessed Dec. 19, 2026).

[15] Pallets Projects. Flask Documentation. https://flask.palletsprojects.com/en/stable/ (accessed Nov. 1, 2026).

[16] OpenJS Foundation. Introduction to Node.js. https://nodejs.org/learn/getting-started/introduction-to-nodejs (accessed Nov. 1, 2026).

[17] Federal Trade Commission. Auto Warranties and Auto Service Contracts. https://consumer.ftc.gov/articles/auto-warranties-and-auto-service-contracts (accessed Dec. 18, 2026).

[18] American Automobile Association (AAA). One-in-Three U.S. Drivers Cannot Pay for an Unexpected Car Repair Bill. April 4, 2017. https://newsroom.aaa.com/2017/04/one-three-u-s-drivers-cannot-pay-unexpected-car-repair-bill/ (accessed Dec. 18, 2026).

[19] CARFAX. CARFAX Data: It's Scary How Many Americans Are Behind on Car Maintenance. October 30, 2023. https://www.prnewswire.com/news-releases/carfax-data-its-scary-how-many-americans-are-behind-on-car-maintenance-301971428.html (accessed Dec. 18, 2026).

[20] Toyota. 2020 Warranty & Maintenance Guide (Camry). https://assets.sia.toyota.com/publications/en/omms-s/T-MMS-20Camry/pdf/T-MMS-20Camry.pdf (accessed Dec. 15, 2026).

[21] Toyota. 2021 Warranty & Maintenance Guide (Corolla). https://assets.sia.toyota.com/publications/en/omms-s/T-MMS-21Corolla/pdf/T-MMS-21Corolla.pdf (accessed Dec. 15, 2026).

[22] Toyota. 2020 Warranty & Maintenance Guide (RAV4). https://assets.sia.toyota.com/publications/en/omms-s/T-MMS-20RAV4/pdf/T-MMS-20RAV4.pdf (accessed Dec. 15, 2026).

[23] Toyota. 2020 Warranty & Maintenance Guide (Highlander). https://assets.sia.toyota.com/publications/en/omms-s/T-MMS-20Highlander/pdf/T-MMS-20Highlander.pdf (accessed Dec. 15, 2026).

[24] Toyota. 2020 Warranty & Maintenance Guide (Tacoma). https://assets.sia.toyota.com/publications/en/omms-s/T-MMS-20Tacoma/pdf/T-MMS-20Tacoma.pdf (accessed Dec. 15, 2026).
