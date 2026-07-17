import logging
import os
import socket
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

try:
    from backend.core.config import(
        ALLOWED_ORIGINS,
        APP_DESCRIPTION,
        APP_TITLE,
        APP_VERSION,
        SPACY_MODEL_PRIMARY,
        SPACY_MODEL_SECONDARY,
        SENTENCE_TRANSFORMER_MODEL,
    )
    from backend.api.routes import router
except ModuleNotFoundError:
    from core.config import(
        ALLOWED_ORIGINS,
        APP_DESCRIPTION,
        APP_TITLE,
        APP_VERSION,
        SPACY_MODEL_PRIMARY,
        SPACY_MODEL_SECONDARY,
        SENTENCE_TRANSFORMER_MODEL,
    )
    from api.routes import router


logger=logging.getLogger('ats_resume_scorer')

@asynccontextmanager
async def lifespan(app:FastAPI):
    logger.info('Starting ATS Resume Analyzer API...')

    logger.info(f'Loading spaCy NLP model: {SPACY_MODEL_PRIMARY}')
    import spacy
    try:
        app.state.nlp = spacy.load(SPACY_MODEL_PRIMARY)
        app.state.spacy_model = SPACY_MODEL_PRIMARY
        logger.info(f'Loaded {SPACY_MODEL_PRIMARY}')
    except OSError as primary_error:
        logger.warning(f'{SPACY_MODEL_PRIMARY} not found — falling back to {SPACY_MODEL_SECONDARY}')
        try:
            app.state.nlp = spacy.load(SPACY_MODEL_SECONDARY)
            app.state.spacy_model = SPACY_MODEL_SECONDARY
            logger.info(f'Loaded {SPACY_MODEL_SECONDARY} (fallback)')
        except OSError as secondary_error:
            logger.warning(
                f'{SPACY_MODEL_SECONDARY} not found — using blank English model instead. '
                'Install spaCy models for better NLP results.'
            )
            app.state.nlp = spacy.blank('en')
            app.state.spacy_model = 'blank_en'
            logger.info('Loaded blank spaCy English model')

    logger.info(f'Loading SentenceTransformer: {SENTENCE_TRANSFORMER_MODEL}')
    from sentence_transformers import SentenceTransformer
    app.state.embedder = SentenceTransformer(SENTENCE_TRANSFORMER_MODEL)
    logger.info(f'Loaded {SENTENCE_TRANSFORMER_MODEL}')

    logger.info('All models loaded. API is ready to serve requests.')

    yield

    logger.info('shutting down the api!!')

app=FastAPI(
    title=APP_TITLE, 
    description=APP_DESCRIPTION, 
    version=APP_VERSION, 
    lifespan=lifespan,
    docs_url='/docs',
    redoc_url='/redoc'
)

app.state.nlp = None
app.state.embedder = None
app.state.spacy_model = 'unknown'

app.add_middleware(
    CORSMiddleware, 
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True, 
    allow_methods     = ['*'],
    allow_headers     = ['*'],

)

app.include_router(router, prefix='/api/v1')

@app.get('/favicon.ico', include_in_schema=False)
def favicon():
    from fastapi.responses import Response
    return Response(status_code=204)


def _get_free_port(default_port: int = 8000) -> int:
    port = int(os.getenv('PORT', str(default_port)))
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        try:
            sock.bind(('127.0.0.1', port))
            return port
        except OSError:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as fallback:
                fallback.bind(('127.0.0.1', 0))
                return fallback.getsockname()[1]


if __name__=='__main__':
    import uvicorn
    port = _get_free_port()
    uvicorn.run(
        app,
        host='127.0.0.1',
        port=port,
        reload=False,
    )