# Azure Serverless Cloud Resume Website

A cloud-integrated portfolio website featuring a
serverless Python backend, persistent visitor tracking,
automated testing, and CI/CD pipelines using Microsoft
Azure and GitHub Actions.

## Live Demo

[View Portfolio Website](https://shloka-patel.github.io/resume-website/)

## Project Overview

This project demonstrates the development and deployment
of a serverless cloud application using Microsoft Azure.
The website integrates a REST API with Azure Cosmos DB
to maintain a persistent visitor counter.

The project implements automated frontend and backend
deployment, unit testing, and secure cloud authentication
using OpenID Connect (OIDC).

## Features

- Responsive personal portfolio website
- Real-time visitor counter on page load
- Serverless Python backend
- Persistent NoSQL database storage
- REST API integration
- Automated backend unit testing
- Automated frontend and backend CI/CD
- Secretless deployment using OIDC
- Role-Based Access Control (RBAC)

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Frontend Hosting | GitHub Pages |
| Backend | Python 3.11 |
| Serverless Computing | Azure Functions |
| Hosting Plan | Azure Flex Consumption |
| Database | Azure Cosmos DB |
| API | HTTP REST API |
| Testing | Pytest, pytest-mock |
| CI/CD | GitHub Actions |
| Authentication | OIDC, Managed Identity |
| Authorization | Azure RBAC |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[Website Visitor] --> B[GitHub Pages]
    B --> C[HTML CSS JavaScript]
    C -->|HTTP GET Request| D[Azure Function App]
    D --> E[Python Visitor Counter API]
    E <-->|Read and Update Count| F[Azure Cosmos DB]
    E -->|JSON Response| C
    C --> G[Display Visitor Count]
```

## CI/CD Architecture

```mermaid
flowchart TD
    A[Developer] --> B[Git Push to Main]
    B --> C[GitHub Actions]
    C --> D[Frontend Workflow]
    C --> E[Backend Workflow]
    D --> F[GitHub Pages Deployment]
    E --> G[Install Dependencies]
    G --> H[Run Unit Tests]
    H --> I{Tests Passed?}
    I -->|Yes| J[Azure OIDC Login]
    I -->|No| K[Stop Deployment]
    J --> L[Azure Function Deployment]
```

## Azure Services Used

### Azure Functions

Hosts the serverless Python backend responsible
for processing HTTP requests and updating the
visitor counter.

### Azure Cosmos DB

Stores the visitor count in a persistent NoSQL
database, allowing the count to be maintained
across website sessions.

### Azure Managed Identity

Provides an identity for GitHub Actions to
authenticate with Azure without maintaining
a long-lived client secret.

### Microsoft Entra ID

Establishes federated identity credentials
for secure OIDC authentication.

### Azure Role-Based Access Control

Grants the deployment identity Website
Contributor permissions scoped to the
Azure Function App.

### Azure Storage Account

Supports the Azure Function App infrastructure
and deployment requirements.

## Repository Structure

```text
resume-website/
├── .github/
│   └── workflows/
│       ├── backend.yml
│       └── static.yml
├── backend/
│   ├── tests/
│   ├── function_app.py
│   ├── host.json
│   ├── requirements.txt
│   ├── requirements-dev.txt
│   └── .funcignore
├── frontend/
│   ├── index.html
│   └── script.js
├── .gitignore
└── README.md
```

## API Endpoint

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/VisitorCounter | Updates and returns the visitor count |

The frontend sends an HTTP request to the Azure
Function, which retrieves and updates the visitor
count in Cosmos DB and returns a JSON response.

## Local Development

Clone the repository:

```bash
git clone https://github.com/Shloka-Patel/resume-website.git
cd resume-website
```

Install backend dependencies:

```bash
cd backend
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

Configure the required environment variables:

- COSMOS_CONNECTION_STRING
- COSMOS_DATABASE_NAME
- COSMOS_CONTAINER_NAME

Install Azure Functions Core Tools and start
the backend locally:

```bash
func start
```

## Unit Testing

The backend includes automated unit tests using
Pytest and pytest-mock.

Run tests from the backend directory:

```bash
python -m pytest -v
```

Tests are executed as part of the backend CI/CD
pipeline before deployment to Azure.

## Automated Deployment

### Frontend Pipeline

- Triggered by pushes to the main branch.
- Publishes static website content to GitHub Pages.

### Backend Pipeline

- Triggered by backend or backend workflow changes.
- Supports manual workflow execution.
- Installs Python dependencies.
- Executes automated unit tests.
- Authenticates with Azure using OIDC.
- Deploys the Azure Function after successful testing.

Both frontend and backend deployment workflows
have been successfully executed and verified.

## Security Implementation

- OpenID Connect for secure deployment authentication.
- No long-lived Azure client secret required for CI/CD.
- Azure Managed Identity with federated credentials.
- Resource-scoped deployment permissions using RBAC.
- Database configuration stored in environment variables.
- Sensitive local configuration excluded from Git.

## Key Learnings

- Serverless cloud application development
- Microsoft Azure resource management
- REST API development and integration
- NoSQL database integration
- Continuous Integration and Continuous Deployment
- Automated software testing
- Cloud identity and access management
- Secure deployment authentication

## Future Enhancements

- Azure Application Insights monitoring
- API rate limiting
- Unique visitor tracking
- Infrastructure as Code using Terraform
- Custom domain integration
- Enhanced website analytics

## Author

**Shloka Patel**

Electronics and Telecommunication Engineering Student

[GitHub Profile](https://github.com/Shloka-Patel)