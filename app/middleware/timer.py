import time
from fastapi import Request
from app.logger_config import logger

async def timing_middleware(request: Request, call_next):
    start = time.perf_counter()
    logger.info(f"""Recieved {request.method} {request.url.path} request.""")
    response = await call_next(request)
    timing = f'{time.perf_counter() - start:.4f}s'
    response.headers['X-Process-Time'] = timing
    logger.info(f'Status: {response.status_code}')
    logger.info(f'Request was completed in {timing}')
    return response