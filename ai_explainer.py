import ast

def explain_code(source_code):

    try:
        tree = ast.parse(source_code)

        explanations = []

        for node in ast.walk(tree):

            if isinstance(node, ast.Assign):

                for target in node.targets:
                    if isinstance(target, ast.Name):
                        explanations.append(
                            f"Line {node.lineno}: "
                            f"Variable '{target.id}' stores a value."
                        )

            elif isinstance(node, ast.FunctionDef):
                explanations.append(
                    f"Line {node.lineno}: "
                    f"Defines a function named '{node.name}'."
                )

            elif isinstance(node, ast.If):
                explanations.append(
                    f"Line {node.lineno}: "
                    "Checks a condition using if statement."
                )

            elif isinstance(node, (ast.For, ast.While)):
                explanations.append(
                    f"Line {node.lineno}: "
                    "Creates a loop to repeat instructions."
                )

            elif isinstance(node, ast.Return):
                explanations.append(
                    f"Line {node.lineno}: "
                    "Returns a value from a function."
                )

            elif isinstance(node, ast.Call):

                if isinstance(node.func, ast.Name):
                    name = node.func.id

                    if name == "print":
                        explanations.append(
                            f"Line {node.lineno}: "
                            "Displays information on the screen."
                        )

                    else:
                        explanations.append(
                            f"Line {node.lineno}: "
                            f"Calls the function '{name}'."
                        )

        explanations.sort(
            key=lambda item: int(item.split(":")[0].split()[1])
        )

        if not explanations:
            return "No supported code structures found."

        return "\n".join(explanations)

    except SyntaxError as error:
        return f"Invalid Python code: {error}"