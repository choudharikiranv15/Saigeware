"""
Configuration package for Flask-Firestore application.
"""

from .firebase_config import get_firestore_client, get_collection, FirestoreConfig

__all__ = ['get_firestore_client', 'get_collection', 'FirestoreConfig']
