
from fastapi import FastAPI, HTTPException
from pydantic import ValidationError

from schemas import QueryRequest, AnalysisRequest
from llm_service import generate_analysis

app = FastAPI(
    title="AI Data Analytics Agent",
    version="0.1.0"
)


@app.get("/")
def home():
    return {"message": "AI Data Analytics Agent"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/analyze", response_model=AnalysisRequest)
def analyze(request: QueryRequest):

    try:
        result = generate_analysis(request.query)

        return result

    except ValidationError:
        raise HTTPException(
            status_code=502,
            detail="Invalid analysis instructions from LLM"
        )

    except Exception as e:
        print(f"Analysis failed: {e}")

        raise HTTPException(
            status_code=502,
            detail="Failed to generate analysis"
        )
