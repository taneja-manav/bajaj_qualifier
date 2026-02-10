from fastapi import FastAPI, HTTPException, Body
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel, Field
from typing import List, Optional, Union, Dict, Any
from utils import calculate_fibonacci, filter_primes, calculate_lcm, calculate_hcf, get_ai_response
import os
from dotenv import load_dotenv

load_dotenv()

# Constants
OFFICIAL_EMAIL = "manav1975.be23@chitkara.edu.in" # REPLACE THIS WITH YOUR ACTUAL EMAIL

app = FastAPI()

# Input Models
class FibonacciRequest(BaseModel):
    fibonacci: int

class PrimeRequest(BaseModel):
    prime: List[int]

class LCMRequest(BaseModel):
    lcm: List[int]

class HCFRequest(BaseModel):
    hcf: List[int]

class AIRequest(BaseModel):
    AI: str

# Response Models
class APIResponse(BaseModel):
    is_success: bool
    official_email: str = OFFICIAL_EMAIL
    data: Optional[Union[List[int], int, str]] = None

@app.get("/")
async def root():
    return FileResponse("templates/index.html")

@app.get("/health")
async def health_check():
    return {
        "is_success": True,
        "official_email": OFFICIAL_EMAIL
    }

@app.post("/bfhl")
async def process_request(payload: Dict[str, Any] = Body(...)):
    """
    Handles the /bfhl POST request with one of 5 keys:
    fibonacci, prime, lcm, hcf, AI
    """
    
    # 1. Validate exactly one key
    valid_keys = {"fibonacci", "prime", "lcm", "hcf", "AI"}
    request_keys = set(payload.keys())
    
    # Intersection to see which valid keys are present
    present_keys = request_keys.intersection(valid_keys)
    
    if len(present_keys) != 1:
        return JSONResponse(
            status_code=400,
            content={
                "is_success": False,
                "official_email": OFFICIAL_EMAIL,
                "error": "Request must contain exactly one valid key: fibonacci, prime, lcm, hcf, AI"
            }
        )

    key = present_keys.pop()
    value = payload[key]
    result = None

    try:
        if key == "fibonacci":
            if not isinstance(value, int) or value < 0:
                 return JSONResponse(status_code=400, content={"is_success": False, "official_email": OFFICIAL_EMAIL, "error": "fibonacci input must be a non-negative integer"})
            result = calculate_fibonacci(value)

        elif key == "prime":
            if not isinstance(value, list) or not all(isinstance(x, int) for x in value):
                return JSONResponse(status_code=400, content={"is_success": False, "official_email": OFFICIAL_EMAIL, "error": "prime input must be a list of integers"})
            result = filter_primes(value)

        elif key == "lcm":
            if not isinstance(value, list) or not all(isinstance(x, int) for x in value):
                return JSONResponse(status_code=400, content={"is_success": False, "official_email": OFFICIAL_EMAIL, "error": "lcm input must be a list of integers"})
            result = calculate_lcm(value)

        elif key == "hcf":
            if not isinstance(value, list) or not all(isinstance(x, int) for x in value):
                return JSONResponse(status_code=400, content={"is_success": False, "official_email": OFFICIAL_EMAIL, "error": "hcf input must be a list of integers"})
            result = calculate_hcf(value)

        elif key == "AI":
            if not isinstance(value, str):
                return JSONResponse(status_code=400, content={"is_success": False, "official_email": OFFICIAL_EMAIL, "error": "AI input must be a string"})
            result = get_ai_response(value)

    except Exception as e:
        # Graceful error handling for unexpected errors
        return JSONResponse(
            status_code=500,
            content={
                "is_success": False,
                "official_email": OFFICIAL_EMAIL,
                "error": str(e)
            }
        )
        
    return {
        "is_success": True,
        "official_email": OFFICIAL_EMAIL, 
        "data": result
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
