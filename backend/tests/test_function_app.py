import json
import azure.functions as func
from unittest.mock import patch
from function_app import VisitorCounter


def create_request():
    return func.HttpRequest(
        method="GET",
        url="/api/VisitorCounter",
        body=b""
    )


def setup_environment(monkeypatch):
    monkeypatch.setenv("COSMOS_CONNECTION_STRING", "mock-connection")
    monkeypatch.setenv("COSMOS_DATABASE_NAME", "ResumeDB")
    monkeypatch.setenv("COSMOS_CONTAINER_NAME", "VisitorCounter")


# Test 1: Successful API response
def test_successful_response(monkeypatch):
    setup_environment(monkeypatch)

    with patch("function_app.CosmosClient") as mock_client:
        container = (
            mock_client.from_connection_string.return_value
            .get_database_client.return_value
            .get_container_client.return_value
        )

        container.patch_item.return_value = {"count": 21}

        response = VisitorCounter.build().get_user_function()(
            create_request()
        )

        assert response.status_code == 200
        assert json.loads(response.get_body()) == {"count": 21}


# Test 2: Correct increment operation
def test_increment_operation(monkeypatch):
    setup_environment(monkeypatch)

    with patch("function_app.CosmosClient") as mock_client:
        container = (
            mock_client.from_connection_string.return_value
            .get_database_client.return_value
            .get_container_client.return_value
        )

        container.patch_item.return_value = {"count": 21}

        VisitorCounter.build().get_user_function()(
            create_request()
        )

        container.patch_item.assert_called_once_with(
            item="visitor-counter",
            partition_key="visitor-counter",
            patch_operations=[
                {
                    "op": "incr",
                    "path": "/count",
                    "value": 1
                }
            ]
        )


# Test 3: Database connection failure
def test_database_connection_failure(monkeypatch):
    setup_environment(monkeypatch)

    with patch("function_app.CosmosClient") as mock_client:
        mock_client.from_connection_string.side_effect = (
            Exception("Database connection failed")
        )

        response = VisitorCounter.build().get_user_function()(
            create_request()
        )

        assert response.status_code == 500
        assert json.loads(response.get_body()) == {
            "error": "Unable to update visitor count"
        }


# Test 4: Database update failure
def test_database_update_failure(monkeypatch):
    setup_environment(monkeypatch)

    with patch("function_app.CosmosClient") as mock_client:
        container = (
            mock_client.from_connection_string.return_value
            .get_database_client.return_value
            .get_container_client.return_value
        )

        container.patch_item.side_effect = Exception(
            "Update failed"
        )

        response = VisitorCounter.build().get_user_function()(
            create_request()
        )

        assert response.status_code == 500


# Test 5: Missing environment variable
def test_missing_environment_variable(monkeypatch):
    setup_environment(monkeypatch)
    monkeypatch.delenv("COSMOS_CONNECTION_STRING")

    with patch("function_app.CosmosClient") as mock_client:
        response = VisitorCounter.build().get_user_function()(
            create_request()
        )

        assert response.status_code == 500
        mock_client.from_connection_string.assert_not_called()