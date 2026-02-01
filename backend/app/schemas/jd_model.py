from pydantic import BaseModel, Field
from typing import List, Optional


class SkillModel(BaseModel):
    skill: str = Field(..., description="Name of the skill")
    weight: int = Field(
        ..., description="Weight or proficiency level of the skill", ge=1, le=5
    )


class HardSkillsModel(BaseModel):
    required_skills: List[SkillModel] = Field(
        ..., description="List of required hard skills"
    )
    nice_to_have_skills: List[SkillModel] = Field(
        ..., description="List of nice-to-have hard skills"
    )


class ExperienceModel(BaseModel):
    years_required: str = Field(..., description="Years of experience required")
    domain_experience: str = Field(
        ..., description="Domain-specific experience required"
    )
    responsibilities: List[str] = Field(..., description="List of job responsibilities")


class WorkEnvironmentModel(BaseModel):
    methodology: List[str] = Field(
        ..., description="List of work methodologies used (e.g., Agile, Scrum)"
    )
    team_size: str = Field(..., description="Size of the team")
    collaboration: List[str] = Field(
        ..., description="Tools and practices for collaboration"
    )
    development_practices: List[str] = Field(
        ..., description="Development practices followed in the workplace"
    )


class LanguageModel(BaseModel):
    language: str = Field(..., description="Language name")
    proficiency_level: str = Field(..., description="Proficiency level in the language")


class JDModel(BaseModel):
    job_title: str = Field(..., description="Title of the job position")
    company_name: Optional[str] = Field(
        None, description="Name of the company offering the job"
    )
    location: Optional[str] = Field(None, description="Location of the job")
    employment_type: Optional[str] = Field(
        None, description="Type of employment (e.g., Full-time, Part-time)"
    )
    seniority_level: str = Field(
        ..., description="Seniority level required for the job"
    )
    contract_type: Optional[str] = Field(
        None, description="Type of contract (e.g., Permanent, Temporary)"
    )
    industry: str = Field(..., description="Industry sector of the job")
    role_summary: str = Field(..., description="Summary of the job role")
    hard_skills: HardSkillsModel = Field(
        ..., description="Hard skills required for the job"
    )
    experience: ExperienceModel = Field(
        ..., description="Experience required for the job"
    )
    work_environment: WorkEnvironmentModel = Field(
        ..., description="Work environment details for the job"
    )
    soft_skills: List[str] = Field(..., description="List of required soft skills")
    languages: List[LanguageModel] = Field(
        ..., description="List of required languages and proficiency levels"
    )
