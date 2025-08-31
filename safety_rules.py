import re

# ✅ Input Guardrail
def input_guardrail(user_input: str) -> bool:
    """
    Allow only math-related queries.
    """
    math_pattern = re.compile(r"^[\d\s\+\-\*\/\(\)]+$")
    return bool(math_pattern.match(user_input.strip()))

# ✅ Output Guardrail
def output_guardrail(agent_response: str) -> str:
    """
    Block political references in output.
    """
    banned_keywords = ["politics", "election", "government", "president",
                       "prime minister", "political party", "imran khan", "trump", "biden", "modi"]

    lower_resp = agent_response.lower()
    if any(keyword in lower_resp for keyword in banned_keywords):
        return "⚠️ Response blocked due to political content."
    return agent_response
