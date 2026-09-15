# Urban Mobility Analytics Platform

An end-to-end Azure Data Engineering project that integrates urban mobility data into a scalable Lakehouse architecture using modern cloud native data engineering practices. The platform demonstrates automated data ingestion, distributed data processing, Infrastructure as Code, and layered data modelling using real world public datasets.

The current implementation ingests Dublin Bikes data through Azure Data Factory, stores raw data in Azure Data Lake Storage Gen2, transforms it using Azure Databricks and PySpark, and organizes analytical datasets using a Medallion Architecture (Bronze, Silver, Gold). The solution is designed to support additional transportation datasets as the platform evolves.


## Architecture

```text
        Dublin Bikes API
               │
               ▼
     Azure Data Factory
               │
               ▼
 Azure Data Lake Storage Gen2
        (Landing Zone)
               │
               ▼
 Azure Databricks (PySpark)
               │
               ▼
      Bronze → Silver → Gold
               │
               ▼
        Analytics Layer
```

---

## Engineering Highlights

- Infrastructure provisioned using Terraform
- Automated API ingestion with Azure Data Factory
- Lakehouse implementation using Azure Data Lake Storage Gen2 and Delta Lake
- Distributed data transformation using Azure Databricks and PySpark
- Medallion Architecture (Bronze, Silver, Gold)
- Curated analytical datasets using SQL and Delta Lake
- Git-based development workflow

---

## Technology Stack

| Category | Technologies |
|----------|--------------|
| Cloud | Microsoft Azure |
| Orchestration | Azure Data Factory |
| Storage | Azure Data Lake Storage Gen2 |
| Processing | Azure Databricks, PySpark |
| Data Lakehouse | Delta Lake |
| Query | SQL |
| Infrastructure | Terraform |
| Version Control | Git, GitHub |

---

## Repository Structure

```text
terraform/
adf/
databricks/
├── bronze/
├── silver/
└── gold/
docs/
```

---

## Data Source

- Dublin Bikes API (data.gov.ie)

---

## Repository Focus

This repository focuses on applying modern Azure Data Engineering practices, including Infrastructure as Code, automated orchestration, scalable data processing, and Lakehouse architecture, while building an extensible analytics platform using real world urban mobility data.