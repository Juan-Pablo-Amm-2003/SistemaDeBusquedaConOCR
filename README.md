# Gestion de Medicamentos - API Semantica

Sistema de busqueda semantica de medicamentos con modelo fine-tuned para terminos farmaceuticos.

## Caracteristicas

- Busqueda semantica optimizada para medicamentos
- Modelo fine-tuned con +5% mejora de accuracy
- API REST con FastAPI
- Embeddings FAISS para busqueda rapida
- Latencia < 100ms P95

## Requisitos

- Docker y Docker Compose
- 4GB RAM minimo
- 2GB espacio en disco

## Instalacion Local (Desarrollo)

```bash
# Clonar repositorio
git clone <tu-repo>
cd GestionDeMedicamentos

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar API en desarrollo
python -m uvicorn src.api:app --reload
```

## Despliegue en Produccion

### Con Docker Compose

```bash
# Construir y ejecutar
docker-compose up -d

# Ver logs
docker-compose logs -f

# Detener
docker-compose down
```

### Variables de Entorno

Crear archivo `.env`:
```env
ENVIRONMENT=production
DEBUG=false
WORKERS=4
HOST=0.0.0.0
PORT=8000
```

## API Endpoints

### Busqueda
- `GET /search?q=paracetamol&k=5&mode=auto` - Busqueda semantica
- `GET /codigo/{codigo}` - Detalle por codigo

### Gestion
- `GET /catalog?page=1&page_size=10` - Catalogo paginado
- `POST /import` - Importar Excel
- `GET /metrics` - Metricas de rendimiento

### OCR
- `POST /ocr-match` - Matching OCR

## Testing

```bash
# Ejecutar tests
pytest tests/

# Evaluar modelo
python scripts/evaluate_accuracy.py
```

## Fine-tuning

Para re-entrenar el modelo:

```bash
# Pipeline completo
python scripts/run_fine_tuning.py

# Solo fine-tuning
python scripts/fine_tune_embeddings.py

# Regenerar embeddings
python scripts/build_embeddings.py
```

## Arquitectura

```
models/fine_tuned/     # Modelo fine-tuned
data/
├── meds.faiss         # Indice FAISS
├── meds_meta.pkl      # Metadata medicamentos
├── evaluation_dataset.csv
└── abbreviations.json
src/
├── api.py            # API FastAPI
└── semantic.py       # Motor de busqueda
scripts/              # Utilidades
```

## KPIs

- **Accuracy**: +5% mejora Top-3
- **Latencia**: <100ms P95
- **Disponibilidad**: 99.9%

## Contribucion

1. Fork el proyecto
2. Crea rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Agrega nueva funcionalidad'`)
4. Push (`git push origin feature/nueva-funcionalidad`)
5. Abre Pull Request

## Licencia

Este proyecto es privado.
