from pydantic import BaseModel
from typing import Optional
from datetime import datetime
##aquí definimos cómo se ven los datos cuando entran y salen de la API
# Schemas para Variant
class VariantBase(BaseModel):
    sample_id: str
    chromosome: str
    position: int
    ref_allele: str
    alt_allele: str
    gene: Optional[str] = None
    impact: Optional[str] = None
    allele_frequency: Optional[float] = None
    clinical_significance: Optional[str] = None

class VariantCreate(VariantBase):
    pass

class VariantResponse(VariantBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Schemas para Sample
class SampleBase(BaseModel):
    sample_id: str
    patient_id: Optional[str] = None
    disease: Optional[str] = None
    sequencing_type: Optional[str] = None

class SampleCreate(SampleBase):
    pass

class SampleResponse(SampleBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Schema para filtros
class VariantFilter(BaseModel):
    gene: Optional[str] = None
    chromosome: Optional[str] = None
    impact: Optional[str] = None
    clinical_significance: Optional[str] = None
    min_allele_frequency: Optional[float] = None
    max_allele_frequency: Optional[float] = None

# Schema para estadísticas
class VariantStats(BaseModel):
    sample_id: str
    total_variants: int
    pathogenic: int
    vus: int
    benign: int
    high_impact: int
    genes_affected: int