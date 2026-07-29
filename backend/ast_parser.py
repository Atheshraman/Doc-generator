import ast


def extract_metadata(tree):
    endpoints = []

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            for decorator in node.decorator_list:

                if isinstance(decorator, ast.Call) and isinstance(decorator.func, ast.Attribute):

                    method = decorator.func.attr.upper()

                    if decorator.args:
                        path = decorator.args[0].value
                    else:
                        path = ""

                    parameters = []

                    for arg in node.args.args:

                        if arg.annotation:

                            if isinstance(arg.annotation, ast.Name):
                                param_type = arg.annotation.id
                            else:
                                param_type = ast.unparse(arg.annotation)

                        else:
                            param_type = "Any"

                        parameters.append({
                            "name": arg.arg,
                            "type": param_type
                        })

                    endpoint = {
                        "function": node.name,
                        "method": method,
                        "path": path,
                        "parameters": parameters
                    }

                    endpoints.append(endpoint)

    return endpoints


def parse_python_file(filename):

    with open(filename, "r", encoding="utf-8") as file:
        code = file.read()

    tree = ast.parse(code)

    return extract_metadata(tree)


def parse_python_text(code):

    tree = ast.parse(code)

    return extract_metadata(tree)