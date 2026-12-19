1. Three Useful AI Contributions

1. **Architecture planning:** I asked AI to suggest a maintainable Python architecture for collecting data from three providers, storing raw and processed records, and displaying them in a dashboard.
2. **Debugging and deployment:** I asked AI to help investigate Python import errors and Azure App Service startup problems. I checked suggestions against application logs and deployment results.
3. **Testing and documentation:** I used AI to develop test ideas, understand GitHub Actions and organise project documentation.

2. AI Mistakes and Detection

1. Initial import-path suggestions did not resolve the Azure `ModuleNotFoundError`. I detected this by checking the deployment logs and simplified the module structure.
2. Initial deployment configuration did not start the application correctly. I identified the issue through Azure logs and corrected the startup configuration.

3. New Technology Learned

I learned Microsoft Azure App Service during this assignment. I explored resource creation, Python runtime configuration, startup commands, deployment through GitHub Actions and application logging by experimenting and troubleshooting.

4. Questions for Stakeholders

1. Should users authenticate through Google, Microsoft or an organisation identity provider?
2. What exact permissions should Admins, Managers and Members have?
3. What are the expected peak concurrent users, collection frequency and data retention requirements?

5. One More Week

I would implement secure integrated authentication, move to a managed relational database, add cloud-based scheduled collection, improve monitoring and perform load and security testing.

6. Reflection

TeamPulse helped me understand API integration, relational database design, testing and cloud deployment. AI accelerated development, but I learned that suggestions must be verified through execution, testing and logs. I remain responsible for understanding and explaining the submitted code.