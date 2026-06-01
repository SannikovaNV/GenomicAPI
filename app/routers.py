from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
import io
from app.database import get_db
from app import models, schemas

router = APIRouter()
##aqui estan todos los endpoints de la API
# ── SAMPLES ──────────────────────────────────────────

@router.post("/samples/", response_model=schemas.SampleResponse)
def create_sample(sample: schemas.SampleCreate, db: Session = Depends(get_db)):
    db_sample = db.query(models.Sample).filter(
        models.Sample.sample_id == sample.sample_id
    ).first()
    if db_sample:
        raise HTTPException(status_code=400, detail="Sample already exists")
    db_sample = models.Sample(**sample.model_dump())
    db.add(db_sample)
    db.commit()
    db.refresh(db_sample)
    return db_sample

@router.get("/samples/{sample_id}", response_model=schemas.SampleResponse)
def get_sample(sample_id: str, db: Session = Depends(get_db)):
    sample = db.query(models.Sample).filter(
        models.Sample.sample_id == sample_id
    ).first()
    if not sample:
        raise HTTPException(status_code=404, detail="Sample not found")
    return sample

# ── VARIANTS ─────────────────────────────────────────

@router.post("/variants/", response_model=schemas.VariantResponse)
def create_variant(variant: schemas.VariantCreate, db: Session = Depends(get_db)):
    db_variant = models.Variant(**variant.model_dump())
    db.add(db_variant)
    db.commit()
    db.refresh(db_variant)
    return db_variant

@router.get("/variants/{sample_id}", response_model=List[schemas.VariantResponse])
def get_variants(sample_id: str, db: Session = Depends(get_db)):
    variants = db.query(models.Variant).filter(
        models.Variant.sample_id == sample_id
    ).all()
    if not variants:
        raise HTTPException(status_code=404, detail="No variants found for this sample")
    return variants

@router.post("/variants/filter/", response_model=List[schemas.VariantResponse])
def filter_variants(filters: schemas.VariantFilter, db: Session = Depends(get_db)):
    query = db.query(models.Variant)
    if filters.gene:
        query = query.filter(models.Variant.gene == filters.gene)
    if filters.chromosome:
        query = query.filter(models.Variant.chromosome == filters.chromosome)
    if filters.impact:
        query = query.filter(models.Variant.impact == filters.impact)
    if filters.clinical_significance:
        query = query.filter(models.Variant.clinical_significance == filters.clinical_significance)
    if filters.min_allele_frequency is not None:
        query = query.filter(models.Variant.allele_frequency >= filters.min_allele_frequency)
    if filters.max_allele_frequency is not None:
        query = query.filter(models.Variant.allele_frequency <= filters.max_allele_frequency)
    return query.all()

# ── STATS ─────────────────────────────────────────────

@router.get("/variants/stats/{sample_id}", response_model=schemas.VariantStats)
def get_variant_stats(sample_id: str, db: Session = Depends(get_db)):
    variants = db.query(models.Variant).filter(
        models.Variant.sample_id == sample_id
    ).all()
    if not variants:
        raise HTTPException(status_code=404, detail="No variants found for this sample")
    return schemas.VariantStats(
        sample_id=sample_id,
        total_variants=len(variants),
        pathogenic=sum(1 for v in variants if v.clinical_significance == "Pathogenic"),
        vus=sum(1 for v in variants if v.clinical_significance == "VUS"),
        benign=sum(1 for v in variants if v.clinical_significance == "Benign"),
        high_impact=sum(1 for v in variants if v.impact == "HIGH"),
        genes_affected=len(set(v.gene for v in variants if v.gene))
    )

# ── VCF UPLOAD ────────────────────────────────────────

@router.post("/upload/vcf/{sample_id}")
async def upload_vcf(sample_id: str, file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.endswith('.vcf'):
        raise HTTPException(status_code=400, detail="File must be a VCF")
    content = await file.read()
    lines = content.decode('utf-8').split('\n')
    variants_added = 0
    for line in lines:
        if line.startswith('#') or not line.strip():
            continue
        fields = line.strip().split('\t')
        if len(fields) < 5:
            continue
        variant = models.Variant(
            sample_id=sample_id,
            chromosome=fields[0],
            position=int(fields[1]),
            ref_allele=fields[3],
            alt_allele=fields[4],
        )
        db.add(variant)
        variants_added += 1
    db.commit()
    return {"message": f"{variants_added} variants loaded from {file.filename}"}