# Infrastructure

Infrastructure as Code (IaC) for the **Urban Mobility Data Platform**, organised into logical layers based on responsibility and lifecycle.

## Architecture

                    Urban Mobility Platform

                             │
            ┌────────────────┼────────────────┐
            │                │                │
            ▼                ▼                ▼
       FOUNDATION       DATA PLATFORM      DATABRICKS
            │                │                │
            │                ├── ADF          └── Workspace
            │                └── RBAC
            │
            ├── Resource Group
            ├── ADLS Gen2
            ├── landing
            └── managed

## Terraform Structure

    terraform/
    ├── foundation/
    ├── data-platform/
    └── databricks/

### Foundation

Persistent Azure infrastructure and storage:

- Resource Group
- ADLS Gen2
- `landing`
- `managed`

### Data Platform

Services supporting data workloads:

- Azure Data Factory
- Managed Identity
- Azure RBAC

### Databricks

Databricks infrastructure and platform configuration:

- Databricks Workspace
- Unity Catalog
- Storage Credentials
- External Locations
- Jobs and Policies

Databricks configuration is being progressively introduced as the platform evolves.

## Design Approach

Infrastructure is separated by **responsibility and lifecycle**. Persistent storage is kept available, while selected Data Platform and Databricks resources can be provisioned or destroyed as required to control development costs.

Each Terraform layer uses a separate state and shares required values through Terraform outputs.

## Objective

Build and continuously evolve a **cloud based Data Platform** demonstrating:

- Infrastructure as Code
- Data platform architecture
- Security and identity
- Governance
- Networking
- CI/CD and operations
- Cost aware infrastructure