1. Data Sources
TeamPulse collects publicly available information from GitHub, Hacker News and Open-Meteo APIs.

The application does not intentionally collect private personal information.

2. Handling External Data
- External API responses are treated as untrusted input.
- API requests use timeouts.
- Failed requests are handled without stopping the entire collection process.
- Raw responses and processed records are stored separately.

3. Secrets and Credentials
- Environment variables are used for configuration.
- The `.env` file is excluded from Git using `.gitignore`.
- Azure deployment credentials are stored in GitHub Actions Secrets.
- Credentials and access tokens must never be committed to the repository.

4. Access Control
The application demonstrates Admin, Manager and Member roles.

The current role selector is intended only for demonstration. It is not secure identity verification or production authentication.

Real deployment would require integrated sign-in and server-side authorization checks.

5. Database Safety
- SQLAlchemy ORM is used for database operations.
- Organisation and team relationships are represented using foreign keys.
- Raw and processed data are stored in separate tables.

6. Known Risks and Limitations
- The application has not undergone professional penetration testing.
- SQLite is not recommended for a high-concurrency production workload.
- The Azure F1 plan is used for demonstration and is not validated for 3,000 concurrent users.
- Cloud-based scheduled collection and production identity management are not implemented.
- Data persistence on the current hosting configuration must be verified before relying on it.

7. Future Improvements
- Add Google or Microsoft authentication.
- Implement secure server-side role-based authorization.
- Move to a managed relational database.
- Add cloud-based scheduled collection.
- Introduce stronger monitoring, audit logs and load testing.

8. Responsible Use
TeamPulse is a demonstration data hub. It should not be used to store sensitive personal, financial or confidential organisational information in its current form.

9. Input Validation and Access-Control Limitations

External API responses are treated as untrusted data. HTTP request timeouts and error handling are used during collection.

SQLAlchemy ORM is used for database operations rather than manually constructing SQL statements from external input.

The current role selector does not establish a user's identity. It must not be treated as a security boundary. Production access requires authenticated identities, server-side permission checks and tests covering cross-organisation and cross-team access.

No claim of complete production security or penetration testing is made.