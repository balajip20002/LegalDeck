"""
MongoDB utility functions for PyMongo connection management.
This module provides helper functions to connect to MongoDB and get database instances.
"""
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ConfigurationError
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

# Global client instance (singleton pattern)
_mongo_client = None


def get_mongo_client():
    """
    Get or create a MongoDB client instance.
    Uses singleton pattern to reuse the same client connection.
    
    Returns:
        MongoClient: MongoDB client instance
        
    Raises:
        ConnectionFailure: If unable to connect to MongoDB
        ConfigurationError: If MongoDB configuration is invalid
    """
    global _mongo_client
    
    if _mongo_client is None:
        try:
            mongo_settings = settings.MONGO_DB_SETTINGS
            host = mongo_settings.get('HOST', 'mongodb://localhost:27017/')
            
            # Build connection parameters
            connection_params = {
                'host': host,
            }
            
            # Add authentication if provided
            if mongo_settings.get('USER') and mongo_settings.get('PASSWORD'):
                connection_params['username'] = mongo_settings.get('USER')
                connection_params['password'] = mongo_settings.get('PASSWORD')
                connection_params['authSource'] = mongo_settings.get('AUTH_SOURCE', 'admin')
            
            _mongo_client = MongoClient(**connection_params)
            
            # Test the connection
            _mongo_client.admin.command('ping')
            logger.info(f"Successfully connected to MongoDB at {host}")
            
        except ConnectionFailure as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            raise
        except ConfigurationError as e:
            logger.error(f"MongoDB configuration error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error connecting to MongoDB: {e}")
            raise
    
    return _mongo_client


def get_mongo_db(db_name=None):
    """
    Get a MongoDB database instance.
    
    Args:
        db_name (str, optional): Name of the database. 
                                 If not provided, uses the default from settings.
    
    Returns:
        Database: MongoDB database instance
        
    Raises:
        ConnectionFailure: If unable to connect to MongoDB
    """
    client = get_mongo_client()
    
    if db_name is None:
        db_name = settings.MONGO_DB_SETTINGS.get('NAME', 'legaldeck_db')
    
    return client[db_name]


def get_mongo_collection(collection_name, db_name=None):
    """
    Get a MongoDB collection instance.
    
    Args:
        collection_name (str): Name of the collection
        db_name (str, optional): Name of the database. 
                                 If not provided, uses the default from settings.
    
    Returns:
        Collection: MongoDB collection instance
        
    Raises:
        ConnectionFailure: If unable to connect to MongoDB
    """
    db = get_mongo_db(db_name)
    return db[collection_name]


def close_mongo_connection():
    """
    Close the MongoDB client connection.
    Useful for cleanup or testing.
    """
    global _mongo_client
    
    if _mongo_client is not None:
        _mongo_client.close()
        _mongo_client = None
        logger.info("MongoDB connection closed")


def test_mongo_connection():
    """
    Test MongoDB connection and return status.
    
    Returns:
        dict: Connection status with 'connected' (bool) and 'message' (str) keys
    """
    try:
        client = get_mongo_client()
        client.admin.command('ping')
        return {
            'connected': True,
            'message': 'Successfully connected to MongoDB'
        }
    except Exception as e:
        return {
            'connected': False,
            'message': f'Failed to connect to MongoDB: {str(e)}'
        }

