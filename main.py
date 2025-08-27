import google.generativeai as genai

# 🔑 Gemini API key set karo
genai.configure(api_key="YOUR_GEMINI_API_KEY")

# -------------------------
# Step 1: Define Tools
# -------------------------
def add(a: int, b: int) -> int:
    return a + b

def multiply(a: int, b: int) -> int:
    return a * b

# -------------------------
# Step 2: Agent Function
# -------------------------
def math_agent(query: str):
    # Gemini ko call karke samjhna hai kya karna hai
    model = genai.GenerativeModel("gemini-1.5-flash")

    prompt = f"""
    You are a helpful math assistant.
    If the query is a math question, decide which tool to use:
    - Use "add(a, b)" for addition
    - Use "multiply(a, b)" for multiplication
    Respond with the tool call in JSON format:
    Example: {{"tool": "add", "a": 5, "b": 7}}

    Query: {query}
    """

    response = model.generate_content(prompt)
    tool_call = response.text.strip()

    print("🤖 Gemini Suggestion:", tool_call)

    # -------------------------
    # Step 3: Execute Tool
    # -------------------------
    try:
        import json
        tool_data = json.loads(tool_call)

        if tool_data["tool"] == "add":
            result = add(tool_data["a"], tool_data["b"])
        elif tool_data["tool"] == "multiply":
            result = multiply(tool_data["a"], tool_data["b"])
        else:
            result = "Unknown tool."

        return f"Answer: {result}"

    except Exception as e:
        return f"Error parsing tool call: {e}"


# -------------------------
# Step 4: Test Cases
# -------------------------
if __name__ == "__main__":
    print(math_agent("What is 5 + 7?"))
    print(math_agent("Multiply 6 and 8"))
    print(math_agent("What is 12 + 30?"))

