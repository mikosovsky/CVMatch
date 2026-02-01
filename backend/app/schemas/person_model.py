from pydantic import BaseModel, Field
from typing import List, Optional


class ExperienceModel(BaseModel):
    company: str = Field(..., description="Name of the company")
    position: str = Field(..., description="Position held at the company")
    start_date: str = Field(..., description="Start date of the experience")
    end_date: str = Field(None, description="End date of the experience")
    responsibilities: str = Field(
        ..., description="Responsibilities held during the experience"
    )


class EducationModel(BaseModel):
    institution: str = Field(..., description="Name of the educational institution")
    degree: str = Field(..., description="Degree obtained")
    field_of_study: str = Field(..., description="Field of study")
    start_date: str = Field(..., description="Date of education started")
    end_date: str = Field(..., description="Date of education ended")
    description: str = Field(..., description="Additional details about the education")


class PersonModel(BaseModel):
    name: str = Field(..., description="Full name of the person")
    surname: str = Field(..., description="Surname of the person")
    email: str = Field(None, description="Email address of the person")
    phone_number: str = Field(..., description="Phone number of the person")
    links: Optional[List[str]] = Field(
        None, description="List of relevant links (e.g., LinkedIn, GitHub)"
    )
    skills: List[str] = Field(..., description="List of skills possessed by the person")
    experiences: List[ExperienceModel] = Field(
        ..., description="List of professional experiences"
    )
    education: List[EducationModel] = Field(
        ..., description="List of educational background"
    )
    github_projects_links: Optional[List[str]] = Field(
        None, description="List of GitHub project links"
    )


class LLMPersonModel(BaseModel):
    skills: List[str] = Field(..., description="List of skills possessed by the person")
    experiences: List[ExperienceModel] = Field(
        ..., description="List of professional experiences"
    )
    education: List[EducationModel] = Field(
        ..., description="List of educational background"
    )
    github_projects_links: Optional[List[str]] = Field(
        None, description="List of GitHub project links"
    )
