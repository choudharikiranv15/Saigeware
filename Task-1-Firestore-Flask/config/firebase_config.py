"""
Firebase Firestore Configuration Module

This module handles the initialization and configuration of Firebase Admin SDK
for connecting to Firestore database.

"""

import os
import firebase_admin
from firebase_admin import credentials, firestore
from dotenv import load_dotenv

# Get the directory where this config file is located
CONFIG_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CONFIG_DIR)

# Load environment variables from project .env file (override existing)
load_dotenv(os.path.join(PROJECT_ROOT, '.env'), override=True)


class FirestoreConfig:
    """
    Singleton class to manage Firestore database connection.
    Ensures only one instance of Firebase app is initialized.
    """

    _instance = None
    _db = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(FirestoreConfig, cls).__new__(cls)
            cls._instance._initialize_firebase()
        return cls._instance

    def _initialize_firebase(self):
        """
        Initialize Firebase Admin SDK with service account credentials.
        """
        try:
            # Check if Firebase app is already initialized
            if not firebase_admin._apps:
                # Get credentials path from environment variable
                cred_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')

                if cred_path and os.path.exists(cred_path):
                    # Initialize with service account credentials
                    cred = credentials.Certificate(cred_path)
                    firebase_admin.initialize_app(cred)
                    print(f"Firebase initialized with credentials from: {cred_path}")
                else:
                    # Try to initialize with default credentials (for cloud environments)
                    firebase_admin.initialize_app()
                    print("Firebase initialized with default credentials")

            # Get Firestore client
            self._db = firestore.client()
            print("Firestore database connection established successfully!")

        except Exception as e:
            print(f"Error initializing Firebase: {str(e)}")
            raise

    @property
    def db(self):
        """
        Get the Firestore database client.

        Returns:
            firestore.Client: Firestore database client instance
        """
        return self._db

    def get_collection(self, collection_name: str):
        """
        Get a reference to a Firestore collection.

        Args:
            collection_name (str): Name of the collection

        Returns:
            CollectionReference: Reference to the specified collection
        """
        return self._db.collection(collection_name)


def get_firestore_client():
    """
    Factory function to get Firestore database client.

    Returns:
        firestore.Client: Firestore database client instance
    """
    config = FirestoreConfig()
    return config.db


def get_collection(collection_name: str):
    """
    Factory function to get a collection reference.

    Args:
        collection_name (str): Name of the collection

    Returns:
        CollectionReference: Reference to the specified collection
    """
    config = FirestoreConfig()
    return config.get_collection(collection_name)
