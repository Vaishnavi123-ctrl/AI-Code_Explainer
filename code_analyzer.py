import ast

def analyze_code(source_code):

    try:
        tree = ast.parse(source_code)

        analysis = {
            "total_lines": len(source_code.splitlines()),
            "functions": [],
            "classes": [],
            "variables": [],
            "imports": [],
            "conditions": 0,
            "loops": 0,
            "function_calls": []
        }

        for node in ast.walk(tree):

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                analysis["functions"].append(node.name)

            elif isinstance(node, ast.ClassDef):
                analysis["classes"].append(node.name)

            elif isinstance(node, (ast.Assign, ast.AnnAssign)):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]

                for target in targets:
                    for item in ast.walk(target):
                        if isinstance(item, ast.Name):
                            analysis["variables"].append(item.id)

            elif isinstance(node, ast.Import):
                for item in node.names:
                    analysis["imports"].append(item.name)

            elif isinstance(node, ast.ImportFrom):
                analysis["imports"].append(node.module or "")

            elif isinstance(node, ast.If):
                analysis["conditions"] += 1

            elif isinstance(node, (ast.For, ast.While)):
                analysis["loops"] += 1

            elif isinstance(node, ast.Call):
                analysis["function_calls"].append(ast.unparse(node.func))

        return analysis

    except SyntaxError as error:
        return {"error": f"Invalid Python code: {error}"}


if __name__ == "__main__":

    sample_code = """
a = 10
b = 20

def add_numbers():
    return a + b

print(add_numbers())
"""

    result = analyze_code(sample_code)

    for key, value in result.items():
        print(f"{key}: {value}")