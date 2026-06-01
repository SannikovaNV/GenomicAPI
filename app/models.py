from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.database import Base
##aquí definimos las tablas de la base de datos
class Variant(Base):
    __tablename__ = "variants"

    id = Column(Integer, primary_key=True, index=True)
    sample_id = Column(String, index=True, nullable=False)
    chromosome = Column(String, nullable=False)
    position = Column(Integer, nullable=False)
    ref_allele = Column(String, nullable=False)
    alt_allele = Column(String, nullable=False)
    gene = Column(String, index=True)
    impact = Column(String)  # HIGH, MODERATE, LOW, MODIFIER
    allele_frequency = Column(Float)
    clinical_significance = Column(String)  # Pathogenic, VUS, Benign
    created_at = Column(DateTime, server_default=func.now())

class Sample(Base):
    __tablename__ = "samples"

    id = Column(Integer, primary_key=True, index=True)
    sample_id = Column(String, unique=True, index=True, nullable=False)
    patient_id = Column(String, index=True)
    disease = Column(String)
    sequencing_type = Column(String)  # WGS, WES, Panel
    created_at = Column(DateTime, server_default=func.now())