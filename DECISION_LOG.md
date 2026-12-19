 1. Technology Stack
Decision: Python, Streamlit, SQLAlchemy, SQLite and Pandas.

Reason: These technologies are easy to maintain, support rapid development and are suitable for a lightweight prototype.

2. Data Providers
Decision: Integrate GitHub API, Hacker News API and Open-Meteo API.

Reason: These are three independent providers offering different types of public data. They allow the application to demonstrate multi-source data collection.

3. Database Design
Decision: Use a relational database with SQLAlchemy ORM.

Reason: The application contains related entities such as organisations, teams, users, raw data and processed data. A relational structure supports relationships and queries.

4. Raw and Processed Data
Decision: Store raw provider responses separately from cleaned processed records.

Reason: This preserves the original collected information and makes the processed data easier to display and analyse.

5. Access Control
Decision: Implement Admin, Manager and Member demo views.

Reason: This demonstrates organisation and team-based data visibility. The current implementation uses a demo role selector and is not production authentication.

6. Web Application
Decision: Use Streamlit.

Reason: It provides a simple interface for displaying collected data, metrics, charts and provider information.

7. Cloud Deployment
Decision:Deploy using Azure App Service.

Reason: It provides a managed platform to host the Python web application without managing a virtual machine.

8. Automation and Testing
Decision: Use GitHub Actions for automated tests, dependency scanning, secret scanning and deployment.

Reason: This helps identify problems whenever changes are pushed to the repository.

9. Current Limitations
- Google or Microsoft sign-in is not implemented.
- The scheduler is currently a local scheduling script, not a cloud-based scheduled service.
- SQLite and the current Azure F1 hosting plan are intended for demonstration, not verified production use at 3,000 concurrent users.
- Production deployment would require stronger authentication, persistent managed database storage and load testing.

10. Assumptions and Open Questions

The following assumptions were made because the assignment did not specify exact business rules:

- Three public providers were selected to demonstrate independent data integration.
- The 3,000-user requirement is treated as a registered-user target, not a confirmed concurrent-user target.
- Admin is intended to oversee the application, Manager to oversee a team, and Member to use regular team information.
- The current role selector is a prototype mechanism, not integrated authentication.

Questions for stakeholders:

1. Should organisation access be restricted to a single organisation per user, or can users belong to multiple organisations?
2. Should Managers be allowed to create, edit or only view team information?
3. What are the expected peak concurrent users, data retention period and collection frequency?

11. One-Developer Maintenance Trade-offs

A lightweight Python application, Streamlit, SQLAlchemy and SQLite were selected to reduce operational complexity for one developer.

GitHub Actions automates testing, security checks and deployment. More complex infrastructure was avoided in the prototype.

The trade-off is that the current design needs stronger authentication, persistent managed database storage and scaling improvements before production use.