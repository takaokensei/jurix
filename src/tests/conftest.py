"""
Pytest configuration and fixtures for Jurix tests.
"""

import os

import pytest
from django.contrib.auth.models import User
from django.db import connection
from django.test import RequestFactory

QA_SETTINGS = {"config.settings_normative_qa", "config.settings_normative_container_qa"}


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "qa_env: needs the isolated audit database (docker-compose.audit.yml)"
    )


def pytest_collection_modifyitems(items):
    """Guards refuse to run outside the audit profile; CI covers these in the qa job."""
    if os.environ.get("DJANGO_SETTINGS_MODULE") in QA_SETTINGS:
        return
    skip = pytest.mark.skip(reason="needs the isolated QA settings and audit database")
    for item in items:
        if "qa_env" in item.keywords:
            item.add_marker(skip)


@pytest.fixture(scope="session")
def django_db_setup(django_db_setup, django_db_blocker):
    """
    Enable pgvector extension in test database.
    """
    with django_db_blocker.unblock():
        if connection.vendor == "postgresql":
            with connection.cursor() as cursor:
                cursor.execute("CREATE EXTENSION IF NOT EXISTS vector;")


@pytest.fixture
def factory():
    """Request factory for testing views."""
    return RequestFactory()


@pytest.fixture
def user(db):
    """Create a test user."""
    return User.objects.create_user(
        username="testuser", email="test@example.com", password="testpass123"
    )


@pytest.fixture
def mock_ollama_response():
    """Mock response from Ollama API."""
    return {
        "embedding": [0.1] * 768,  # Mock embedding vector
        "response": "This is a mock response from Ollama",
    }
