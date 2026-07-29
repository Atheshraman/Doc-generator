import json


def extract_openapi_metadata(data):

    apis = []

    for path, methods in data["paths"].items():

        for method, info in methods.items():

            apis.append({

                "method": method.upper(),

                "path": path,

                "summary": info.get("summary", ""),

                "parameters": info.get("parameters", [])

            })

    return apis


def parse_openapi(filename):

    with open(filename, "r", encoding="utf-8") as f:

        data = json.load(f)

    return extract_openapi_metadata(data)


def parse_openapi_text(code):

    data = json.loads(code)

    return extract_openapi_metadata(data)