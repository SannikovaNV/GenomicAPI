from fastapi import FastAPI
from app.database import engine, Base
from app.routers import router

# Crear tablas en la base de datos automáticamente
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GenomicAPI",
    description="REST API for querying and processing genomic variants from clinical samples",
    version="1.0.0",
    contact={
        "name": "Natalia Sannikova",
        "url": "https://github.com/SannikovaNV",
        "email": "nataliasannikovahuelva@gmail.com"
    }
)

app.include_router(router, prefix="/api/v1", tags=["Genomics"])

@app.get("/")
def root():
    return {
        "message": "Welcome to GenomicAPI",
        "docs": "/docs",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}