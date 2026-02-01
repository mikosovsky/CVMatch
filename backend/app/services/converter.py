from backend.app.schemas.person_model import PersonModel
from backend.app.schemas.person_sqlmodel import Person, Link, Experience, Education, GitHubProjectLink, Skill

def convert_person_model_to_sqlmodel(person_model: PersonModel) -> Person:
    person_sqlmodel = Person(
        name=person_model.name,
        surname=person_model.surname,
        email=person_model.email,
        phone_number=person_model.phone_number,
    )

    person_sqlmodel.links = [
        Link(url=link) for link in person_model.links
    ]

    person_sqlmodel.experiences = [
        Experience(
            company=exp.company,
            position=exp.position,
            start_date=exp.start_date,
            end_date=exp.end_date,
            responsibilities=exp.responsibilities,
        ) for exp in person_model.experiences
    ]

    person_sqlmodel.education = [
        Education(
            institution=edu.institution,
            degree=edu.degree,
            field_of_study=edu.field_of_study,
            start_date=edu.start_date,
            end_date=edu.end_date,
            description=edu.description,
        ) for edu in person_model.education
    ]

    person_sqlmodel.github_projects_links = [
        GitHubProjectLink(
            url=proj,
            project_name=None,
            description=None,
        ) for proj in person_model.github_projects_links
    ]

    person_sqlmodel.skills = [
        Skill(name=skill)
        for skill in person_model.skills
    ]

    return person_sqlmodel