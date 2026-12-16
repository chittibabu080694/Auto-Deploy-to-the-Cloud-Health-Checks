​Auto Deploy to Cloud Health Checks
​Automated CI/CD pipeline for testing and deploying a Flask application.
​Pipeline Architecture
[Commit to Main]
         │
         ▼
[GitHub Actions (CI)]
  - Linting (flake8)
  - Testing (pytest)
         │
         ▼ (if passed)
[Render Deploy Hook]
         │
         ▼
[Render Web Service]
         │
         ▼
[Live Site]
Live URL
​Live Application: https://automated-tests-ci-with-github-actions.onrender.com
​Features
​Automated Testing & Linting: GitHub Actions checks code quality and runs unit tests before deployment.
​Continuous Deployment: Uses Render Deploy Hooks triggered only after CI passes.
​Health Checks: Includes /health endpoint to verify database connectivity.
​Request Logging: Logs HTTP methods, paths, status codes, and response times.
​Setup Steps
​1. Database Setup
​Set up a managed PostgreSQL database.
​Note down the connection string URL.
​2. Render Web Service Configuration
​Create a new Web Service on Render linked to your GitHub repo.
​Configure the environment variable: DATABASE_URL with your connection string.
​Set the Health Check path to /health.
​Disable Auto-Deploy in Build & Deploy settings.
​Copy the generated Deploy Hook URL.
​3. GitHub Secrets
​In your GitHub Repository, go to Settings > Secrets and variables > Actions.
​Create a new repository secret named RENDER_DEPLOY_HOOK and paste your Render Deploy Hook URL.
​4. CI/CD Workflow
​The pipeline is defined in .github/workflows/deploy.yml.
​It executes pytest and flake8 automatically on pushes to main.
​Upon success, it triggers the Render deploy hook.
