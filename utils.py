import math
import google.generativeai as genai
import os
from typing import List

def calculate_fibonacci(n: int) -> List[int]:
    """Generates Fibonacci series up to n terms."""
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence

def is_prime(n: int) -> bool:
    """Checks if a number is prime."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def filter_primes(arr: List[int]) -> List[int]:
    """Filters prime numbers from a list."""
    return [num for num in arr if is_prime(num)]

def calculate_hcf(arr: List[int]) -> int:
    """Calculates HCF of a list of numbers."""
    if not arr:
        return 0
    result = arr[0]
    for i in range(1, len(arr)):
        result = math.gcd(result, arr[i])
    return result

def calculate_lcm(arr: List[int]) -> int:
    """Calculates LCM of a list of numbers."""
    if not arr:
        return 0
    
    # Helper for 2 numbers
    def lcm_two(a, b):
        return abs(a * b) // math.gcd(a, b) if a and b else 0

    result = arr[0]
    for i in range(1, len(arr)):
        result = lcm_two(result, arr[i])
    return result

def get_ai_response(question: str) -> str:
    """Fetches response from Google Gemini API."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "Configure GEMINI_API_KEY"
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemma-2-27b-it")
        response = model.generate_content(question)
        print(response.text)
        # Requirement: "Single-word AI response"
        # We'll try to extract the first word or ask the model to be brief.
        # But safest is to return the text. Wait, requirement says "Single-word AI response".
        # Let's hint the model.
        
        brief_question = f"Answer in a single word: {question}"
        response = model.generate_content(brief_question)
        return response.text.strip().split()[0] # Take first word just in case
    except Exception as e:
        return f"Error: {str(e)}"
