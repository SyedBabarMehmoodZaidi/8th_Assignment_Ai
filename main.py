from agents.math_agent import MathAgent
from safety_rules import input_guardrail, output_guardrail

def run_agent():
    agent = MathAgent()

    print("=== Math Agent with Guardrails (Gemini) ===")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break

        
        if not input_guardrail(user_input):
            print("Agent: ❌ Only math queries are allowed.")
            continue

      
        raw_response = agent.run(user_input)

        
        final_response = output_guardrail(raw_response)

        print(f"Agent: {final_response}")

if __name__ == "__main__":
    run_agent()
