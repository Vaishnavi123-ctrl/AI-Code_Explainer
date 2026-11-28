from ai_explainer import explain_code

# Sample Python code
sample_code = """
a = 10
b = 20
print(a + b)
"""

# Call AI explanation function
result = explain_code(sample_code)

# Display result
print("===== AI CODE EXPLANATION =====")
print(result)