"""External service clients and connections."""

import redis
from pymongo import MongoClient
from confluent_kafka import Producer
import os

# Redis
def get_redis_client():
    """Get Redis client."""
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
    return redis.from_url(redis_url)

# MongoDB
def get_mongo_client():
    """Get MongoDB client."""
    mongo_url = os.getenv("MONGO_URL", "mongodb://ims_user:ims_password@localhost:27017/ims_db")
    client = MongoClient(mongo_url)
    return client["ims_db"]

# Kafka
def get_kafka_producer():
    """Get Kafka producer."""
    kafka_brokers = os.getenv("KAFKA_BROKERS", "localhost:9092")
    return Producer({
        'bootstrap.servers': kafka_brokers,
        'client.id': 'ims-producer',
    })

# Lazy initialization
_redis_client = None
_mongo_client = None
_kafka_producer = None


def init_clients():
    """Initialize all external clients."""
    global _redis_client, _mongo_client, _kafka_producer
    _redis_client = get_redis_client()
    _mongo_client = get_mongo_client()
    _kafka_producer = get_kafka_producer()


def get_services():
    """Get initialized service clients."""
    return {
        'redis': _redis_client,
        'mongo': _mongo_client,
        'kafka': _kafka_producer,
    }
