# Urban Mobility Spark

A containerized **Apache Spark and PySpark data processing pipeline** for urban mobility data, using real-world Dublin Bikes data.

## Overview

This project implements a scalable data-processing workflow that ingests mobility data and transforms it through **Raw, Bronze, Silver, and Gold layers**.

It demonstrates practical experience with **PySpark, distributed data processing, data transformation, and Spark performance concepts**.

## Architecture

```text
Dublin Bikes API
       │
       ▼
    Raw Data
       │
       ▼
     Bronze
       │
       ▼
     Silver
       │
       ▼
      Gold
```

## Project Structure

```text
urban-mobility-spark/
├── config/
├── data/
│   ├── raw/
│   ├── bronze/
│   ├── silver/
│   └── gold/
├── docker/
├── jobs/
├── notebooks/
└── tests/
```

## Spark Engineering

* PySpark DataFrames and Spark SQL
* Transformations, actions, and lazy evaluation
* Distributed processing and parallelism
* Partitions, tasks, stages, and jobs
* Shuffles, joins, and aggregations
* Data partitioning and performance optimization
* Parquet and Delta Lake
* Reusable Spark jobs and testing

## Technology

**Apache Spark 4.0.1 · PySpark · Python · Docker · Jupyter · VS Code**

## Development

The Spark runtime is containerized with Docker, with PySpark applications developed through notebooks and reusable Python jobs.

The repository is structured to support scalable data processing, layered data transformation, experimentation, and testing.
