A lightweight organisation data hub that collects information from multiple independent providers, stores raw and processed data separately, and presents the information through an interactive web dashboard.

1. Project Overview

TeamPulse is developed to demonstrate how data from different external sources can be collected, stored, processed and presented through a centralised application.

The application supports three demonstration roles:

- **Admin:** Can view all available demo records.
- **Manager:** Can view records associated with the assigned team.
- **Member:** Can view records associated with the assigned team.

The project is developed using Python and deployed on Microsoft Azure App Service.

2. Live Application and Repository

- **Live Application:** https://teampulse-lahari-20261219.azurewebsites.net
- **GitHub Repository:** https://github.com/L4639/TeamPulse

3. Features

- Collection of data from three independent API providers.
- Separate storage for raw and processed data.
- Relational database design using SQLAlchemy.
- Interactive Streamlit dashboard.
- Admin, Manager and Member demonstration views.
- Data visualisation and summary metrics.
- Automated testing using Pytest.
- Automated CI/CD using GitHub Actions.
- Dependency vulnerability scanning and repository secret scanning.

4. Data Providers

TeamPulse integrates the following providers:

| Provider | Data collected | API |
|---|---|---|
| GitHub | Repository information | GitHub REST API |
| Hacker News | Top stories | Hacker News Firebase API |
| Open-Meteo | Weather information | Open-Meteo API |

Each provider is collected independently. Request timeouts and API errors are handled so that a failure from one provider does not unnecessarily stop the other collection operations.

5. System Architecture

flowchart TD
    A[GitHub API] --> D[Data Collector]
    B[Hacker News API] --> D
    C[Open-Meteo API] --> D
    D --> E[Raw Data Storage]
    D --> F[Data Processing]
    F --> G[Processed Data Storage]
    E --> H[(Relational Database)]
    G --> H
    H --> I[Streamlit Dashboard]
    I --> J[Admin View]
    I --> K[Manager View]
    I --> L[Member View]


Workflow

1. The data collector requests information from external providers.
2. Original API responses are stored in the raw data table.
3. Relevant information is extracted and cleaned.
4. Processed information is stored separately.
5. The dashboard retrieves and displays the stored information.
6. Demo role filtering controls which records are displayed.

6. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Web application | Streamlit |
| Database | SQLite |
| ORM | SQLAlchemy |
| Data processing | Pandas |
| Visualisation | Plotly |
| API integration | Requests |
| Automated testing | Pytest |
| CI/CD | GitHub Actions |
| Cloud hosting | Microsoft Azure App Service |

7. Database Design

A relational database is used because the application contains related entities such as organisations, teams and users.

 Database tables

| Table | Purpose |
|---|---|
| organisations | Stores organisation information |
| teams | Stores teams belonging to organisations |
| users | Stores user and role information |
| raw_data | Stores original provider responses |
| processed_data | Stores cleaned and structured records |

 Relationships

- One organisation can contain multiple teams.
- One organisation can contain multiple users.
- One team can contain multiple users.
- Raw and processed records can be associated with an organisation and team.

 Why SQLite?

SQLite was selected because it is lightweight, simple to configure and suitable for this prototype.

SQLAlchemy provides database interaction through ORM models. The project also includes a database reporting script demonstrating a join and aggregate query.

**Production consideration:** A managed relational database would be more appropriate for a larger concurrent workload.

8. Role-Based Demonstration

| Role | Demonstration permission |
|---|---|
| Admin | View all available demo records |
| Manager | View records belonging to the assigned team |
| Member | View records belonging to the assigned team |

**Important:** The current implementation uses a role selector for demonstration. It does not implement secure Google or Microsoft authentication. Production use requires identity verification and server-side authorization.

9. Project Structure

```text
TeamPulse/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│
├── services/
│   ├── access

19. Database Indexing Strategy

The following indexes are recommended for improving query performance as the application grows:

- `users.email`: unique index for user lookup.
- `users.organisation_id`: organisation-based filtering.
- `users.team_id`: team-based filtering.
- `teams.organisation_id`: finding teams within an organisation.
- `raw_data.organisation_id` and `raw_data.team_id`: scoped raw-data retrieval.
- `processed_data.organisation_id`, `processed_data.team_id` and `processed_data.created_at`: scoped and time-based dashboard queries.

Some uniqueness constraints are already enforced by the database. The remaining indexes are recommendations for a production deployment and should be added after measuring query performance.

20. Usage and Scalability Assumptions

The target audience is approximately 3,000 registered users across multiple organisations and teams.

For planning purposes, this is treated as a registered-user population, not 3,000 simultaneous active sessions. Actual peak concurrency, API request frequency, data retention and record volume need confirmation from stakeholders.

The current prototype has not been load-tested for this population. A production version would require a managed database, suitable hosting capacity, caching, monitoring and load testing.

21. Monthly Cloud Cost Estimate

The current demonstration uses an Azure App Service F1 free hosting plan and public API providers. The current prototype therefore has no separately priced managed database or paid API dependency configured.

A reliable production monthly cost for 3,000 users cannot be stated without knowing peak concurrency, database storage, data retention, traffic and monitoring requirements.

For a production estimate, the following components must be priced using the Azure Pricing Calculator:

- Scaled Azure App Service hosting.
- Managed relational database.
- Storage and backup.
- Monitoring and application logs.
- Network and data transfer where chargeable.

The current Azure budget alert provides spending notifications; it does not automatically stop resource consumption.

22. Assessor Access Instructions

The live demonstration currently uses a role selector rather than integrated identity authentication.

Assessors can open the live application and select Admin, Manager or Member from the available demo role selector to inspect the corresponding demonstration view.

These are demonstration views, not independently authenticated user accounts. Secure Google or Microsoft sign-in remains a future improvement.

23. Known Limitations

- Integrated Google/Microsoft authentication is not implemented.
- Role selection is demonstration-only and is not secure authentication.
- Team-level demo filtering is implemented, but full user-level isolation is not verified.
- Cloud-based scheduled collection is not implemented.
- SQLite persistence on the current Azure hosting configuration must be verified.
- No load test has established support for 3,000 concurrent users.
- Some recommended database indexes have not yet been implemented.