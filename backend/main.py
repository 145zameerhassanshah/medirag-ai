"""Backward-compatible entrypoint: uvicorn main:app works unchanged."""
from app.main import app
import utils.transport
import utils.session
