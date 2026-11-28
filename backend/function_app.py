import azure.functions as func
from azure.cosmos import CosmosClient
import json
import os
import logging

app = func.FunctionApp(
    http_auth_level=func.AuthLevel.ANONYMOUS
)


@app.route(route="VisitorCounter", methods=["GET"])
def VisitorCounter(req: func.HttpRequest) -> func.HttpResponse:

    try:
        connection_string = os.environ["COSMOS_CONNECTION_STRING"]
        database_name = os.environ["COSMOS_DATABASE_NAME"]
        container_name = os.environ["COSMOS_CONTAINER_NAME"]

        client = CosmosClient.from_connection_string(
            connection_string
        )

        database = client.get_database_client(database_name)
        container = database.get_container_client(container_name)

        item = container.patch_item(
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

        return func.HttpResponse(
            json.dumps({"count": item["count"]}),
            mimetype="application/json",
            status_code=200
        )

    except Exception:
        logging.exception("Visitor counter failed")

        return func.HttpResponse(
            json.dumps({"error": "Unable to update visitor count"}),
            mimetype="application/json",
            status_code=500
        )