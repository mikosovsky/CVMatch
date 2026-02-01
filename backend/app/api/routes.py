from fastapi import APIRouter
from backend.app.schemas.jd_model import JDModel
from backend.app.services.extract import ExtractorOpenAI

router = APIRouter()


@router.post("/jd")
async def process_job_description(jd: str):
    """POST endpoint to process a job description and extract structured data.
    Args:
        jd (str): The job description text.
    Returns:
        JDModel: The extracted job description data in structured format.
    """
    extractor = ExtractorOpenAI(
        pydantic_object=JDModel,
        system_prompt="Based on the following job description, extract the details into the specified format:",
    )
    jd_data = extractor.extract(jd)
    return jd_data
