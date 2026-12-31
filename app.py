
import pandas as pd

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import ValidationError
from starlette.concurrency import run_in_threadpool

from schemas import (
    QueryRequest,
    AnalysisRequest,
    DatasetInfo
)

from dataset_service import (
    read_csv_file,
    inspect_dataset
)

from dataset_store import (
    save_dataset,
    get_dataset
)

from llm_service import generate_analysis


app = FastAPI(
    title="AI Data Analytics Agent",
    version="0.2.0"
)

MAX_FILE_SIZE = 5 * 1024 * 1024


@app.get("/")
def home():

    return {
        "message": "AI Data Analytics Agent"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/upload", response_model=DatasetInfo)
async def upload_dataset(
    file: UploadFile = File(...)
):

    try:

        if not file.filename or not file.filename.lower().endswith(".csv"):

            raise HTTPException(
                status_code=400,
                detail="Only CSV files are supported"
            )

        content = await file.read(MAX_FILE_SIZE + 1)

        if len(content) > MAX_FILE_SIZE:

            raise HTTPException(
                status_code=413,
                detail="File exceeds 5 MB limit"
            )

        df = await run_in_threadpool(
            read_csv_file, content
        )

        dataset_info = await run_in_threadpool(
            inspect_dataset, df
        )

        dataset_id = save_dataset(df)

        return {
            "dataset_id": dataset_id,
            "filename": file.filename,
            **dataset_info
        }

    except HTTPException:
        raise

    except (
        ValueError,
        UnicodeDecodeError,
        pd.errors.EmptyDataError,
        pd.errors.ParserError
    ):

        raise HTTPException(
            status_code=400,
            detail="Invalid or empty CSV file"
        )

    finally:
        await file.close()


@app.get("/datasets/{dataset_id}")
def dataset_details(dataset_id: str):

    try:

        df = get_dataset(dataset_id)

        return {
            "dataset_id": dataset_id,
            **inspect_dataset(df)
        }

    except KeyError:

        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )


@app.post(
    "/analyze",
    response_model=AnalysisRequest
)
def analyze(request: QueryRequest):

    try:

        df = get_dataset(request.dataset_id)

    except KeyError:

        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )

    columns = df.columns.tolist()

    data_types = {
        column: str(dtype)
        for column, dtype in df.dtypes.items()
    }

    try:

        result = generate_analysis(
            request.query,
            columns,
            data_types
        )

    except ValidationError:

        raise HTTPException(
            status_code=502,
            detail="Invalid LLM response structure"
        )

    except Exception:

        raise HTTPException(
            status_code=502,
            detail="Failed to generate analysis"
        )

    # Validate LLM-generated column names

    if (
        result.column is not None
        and result.column not in columns
    ):

        raise HTTPException(
            status_code=502,
            detail="LLM returned an invalid column"
        )

    if (
        result.filter_column is not None
        and result.filter_column not in columns
    ):

        raise HTTPException(
            status_code=502,
            detail="LLM returned an invalid filter column"
        )

    return result
