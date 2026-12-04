from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found")

print("API key loaded successfully")

client=genai.Client(api_key=api_key)

user_input=input("Enter your prompt").strip()

if not user_input: 
    raise ValueError("Input cannot be empty. Kindly insert your prompt.")

try:
    response=client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_input
)

except Exception as e:
    print(f"API request failed: {e}")
    exit(1)


print(response.text)
prompt_token_count=response.usage_metadata.prompt_token_count
candidates_token_count=response.usage_metadata.candidates_token_count
total_token_count=prompt_token_count + candidates_token_count

def calculated_API_cost(input_tokens, output_tokens):
    input_price=0.25
    output_price=1.50
    
    input_cost= (input_tokens/1000000)*input_price
    output_cost=(output_tokens/1000000)*output_price

    total_cost= input_cost + output_cost
    return total_cost

total_cost=calculated_API_cost(
    prompt_token_count,
    candidates_token_count
)


print("Input tokens:", prompt_token_count)
print("Output tokens:", candidates_token_count)
print("Total tokens:", total_token_count)
print(f"Total Cost: ${total_cost: .8f}")

