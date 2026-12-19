1. How AI Assisted During Development

AI tools were used as development support while building TeamPulse.

Task 1: Project Architecture
**Instruction given:** Help design a simple organisation data hub using Python, a relational database and a web interface.

**How it helped:** AI helped plan the project structure, database tables, data collection pipeline and dashboard components.

Task 2: Debugging and Deployment
**Instruction given:** Help identify and resolve Python import errors and deployment problems on Azure App Service.

**How it helped:** AI suggested troubleshooting steps, including correcting module imports and configuring the application startup command.

Task 3: Testing and Documentation
**Instruction given:** Help create automated tests and prepare project documentation.

**How it helped:** AI assisted with test-case ideas, GitHub Actions configuration, documentation structure and deployment explanations.

2. AI Mistakes and How They Were Identified

Mistake 1: Python Import Errors
Some initial deployment suggestions did not resolve the `ModuleNotFoundError` related to the services package.

**How it was identified:** The Azure application logs continued to show the import error.

**How it was addressed:** The import structure was simplified, and the required modules were placed at the project root.

Mistake 2: Deployment Configuration
The initial deployment configuration did not successfully start the application.

**How it was identified:** The deployed application was not loading correctly, and the Azure logs were checked.

**How it was addressed:** The startup command and deployment configuration were corrected and tested again.

3. New Technology Learned

**Technology:** Microsoft Azure App Service.

I learned how to deploy a Python web application using Azure App Service. I explored application configuration, startup commands, deployment through GitHub Actions and the use of deployment secrets.

I learned through documentation, experimentation, debugging and repeated deployment attempts.

4. Questions for Stakeholders

1. Should users sign in using Google, Microsoft or an organisation-provided identity system?
2. What exact information should Admins, Managers and Members be allowed to access?
3. How frequently should data be collected, and how long should raw and processed records be retained?

5. What I Would Do With One More Week

If I had one additional week, I would:

- Implement secure Google or Microsoft authentication.
- Move the database to a managed cloud database.
- Implement cloud-based scheduled data collection.
- Improve monitoring and error reporting.
- Perform load testing against the expected 3,000-user requirement.
- Improve the dashboard based on stakeholder feedback.

6. Personal Reflection

Building TeamPulse helped me understand how different parts of a software application work together, from API integration and database design to testing and cloud deployment.

AI was useful as a development assistant, but its suggestions were not always correct. I learned to verify suggestions by running the application, checking errors and testing the results.

The project improved my practical understanding of Python development, relational databases, automated testing, GitHub Actions and cloud deployment.