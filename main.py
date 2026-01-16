from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI(title="LogisticsPulse API")
client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

class DisruptionReport(BaseModel):
    raw_text: str
    source_location: str

@app.get("/")
def read_root():
    return {"status": "LogisticsPulse System Active", "version": "1.0.0"}

@app.post("/analyze-disruption")
async def analyze_report(report: DisruptionReport):
    """
    Uses LLM to extract supply chain risk levels from raw text.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a supply chain analyst. Categorize the following text into a risk level: Low, Medium, or High."},
                {"role": "user", "content": report.raw_text}
            ]
        )
        
        risk_level = response.choices[0].message.content
        return {
            "location": report.source_location,
            "analysis": risk_level,
            "status": "Processed"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))