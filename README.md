# GenomicAPI 

A REST API for querying and processing genomic variants from clinical samples, built with FastAPI and PostgreSQL.

## Overview

GenomicAPI provides a scalable backend for managing genomic variant data from NGS pipelines. Designed for clinical bioinformatics workflows, it supports variant storage, filtering, and statistical analysis across patient samples.

## Features

- **Variant Management** — store and retrieve genomic variants with clinical annotations
- **Advanced Filtering** — filter by gene, chromosome, impact, clinical significance, and allele frequency
- **Clinical Statistics** — per-sample summary of pathogenic, VUS, and benign variants
- **VCF Upload** — parse and ingest VCF files directly via API
- **Interactive Docs** — auto-generated Swagger UI at `/docs`

## Tech Stack

- **FastAPI** — modern Python web framework
- **PostgreSQL** — relational database for variant storage
- **SQLAlchemy** — ORM for database interactions
- **Pydantic** — data validation and serialization
- **Uvicorn** — ASGI server

## Installation

```bash
# Clone the repository
git clone https://github.com/SannikovaNV/GenomicAPI.git
cd GenomicAPI

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up PostgreSQL
sudo -u postgres psql -c "CREATE DATABASE genomicdb;"
sudo -u postgres psql -c "CREATE USER genomicuser WITH PASSWORD 'genomic123';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE genomicdb TO genomicuser;"

# Run the API
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/samples/` | Create a new sample |
| GET | `/api/v1/samples/{sample_id}` | Get sample details |
| POST | `/api/v1/variants/` | Add a variant |
| GET | `/api/v1/variants/{sample_id}` | Get all variants for a sample |
| POST | `/api/v1/variants/filter/` | Filter variants by criteria |
| GET | `/api/v1/variants/stats/{sample_id}` | Get variant statistics |
| POST | `/api/v1/upload/vcf/{sample_id}` | Upload and parse a VCF file |

## Example Usage

```bash
# Create a sample
curl -X POST "http://127.0.0.1:8000/api/v1/samples/" \
-H "Content-Type: application/json" \
-d '{"sample_id": "NF001", "patient_id": "PAT001", "disease": "Neurofibromatosis Type 1", "sequencing_type": "WGS"}'

# Get variant statistics
curl "http://127.0.0.1:8000/api/v1/variants/stats/NF001"
```

## Clinical Context

This API was designed with clinical genomics workflows in mind, supporting:
- Somatic mosaicism detection (low allele frequency variants)
- Rare disease variant interpretation (NF1, cardiology panels)
- Multi-sample cohort analysis

## Author

**Natalia Sannikova** — Bioinformatician & Clinical Data Engineer
- GitHub: [SannikovaNV](https://github.com/SannikovaNV)
- LinkedIn: [natalia-sannikova-nv](https://www.linkedin.com/in/natalia-sannikova-nv)
