from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional

class Person(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    surname: str
    email: str
    phone_number: str
    links: List["Link"] = Relationship(back_populates="person")
    experiences: List["Experience"] = Relationship(back_populates="person")
    education: List["Education"] = Relationship(back_populates="person")
    github_projects_links: List["GitHubProjectLink"] = Relationship(back_populates="person")
    skills: List["Skill"] = Relationship(back_populates="person")

class Link(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    person_id: Optional[int] = Field(default=None, foreign_key="person.id", index=True)

    url: str
    
    person: Person = Relationship(back_populates="links")

class Experience(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    person_id: Optional[int] = Field(default=None, foreign_key="person.id", index=True)

    company: str
    position: str
    start_date: str
    end_date: str
    responsibilities: str

    person: Person = Relationship(back_populates="experiences")

class Education(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    person_id: Optional[int] = Field(default=None, foreign_key="person.id", index=True)

    institution: str
    degree: str
    field_of_study: str
    start_date: str
    end_date: str
    description: str

    person: Person = Relationship(back_populates="education")

class GitHubProjectLink(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    person_id: Optional[int] = Field(default=None, foreign_key="person.id", index=True)

    url: str
    project_name: Optional[str] = Field(None, description="Name of the GitHub project")
    description: Optional[str] = Field(None, description="Description of the GitHub project")

    person: Person = Relationship(back_populates="github_projects_links")

class Skill(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    person_id: Optional[int] = Field(default=None, foreign_key="person.id", index=True)

    name: str

    person: Person = Relationship(back_populates="skills")