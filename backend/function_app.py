import azure.functions as func
import json

app = func.FunctionApp(
    http_auth_level=func.AuthLevel.ANONYMOUS
)

@app.route(route="VisitorCounter", methods=["GET"])
def VisitorCounter(req: func.HttpRequest) -> func.HttpResponse:

    return func.HttpResponse(
        json.dumps({"count": 1}),
        mimetype="application/json",
        status_code=200
    )