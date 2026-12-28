"""The parts of a resume. Plain data with no knowledge of HTML, files or browsers."""
from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Link:
    label: str
    url: str


@dataclass(frozen=True)
class Topic:
    """A name with a line of text, such as a skill or a technology stack."""

    name: str
    text: str


@dataclass(frozen=True)
class ContactPoint:
    icon: str
    label: str
    text: str
    url: str | None = None


@dataclass(frozen=True)
class Person:
    title: str
    first_names: str
    last_name: str
    role: str
    qualification: str

    @property
    def full_name(self) -> str:
        return f"{self.title} {self.first_names} {self.last_name}"


@dataclass(frozen=True)
class Project:
    name: str
    text: str
    links: Sequence[Link]
    stack: Topic


@dataclass(frozen=True)
class Job:
    role: str
    company: str
    dates: str
    intro: str
    duties: Sequence[str]
    stack: Topic


@dataclass(frozen=True)
class School:
    name: str
    award: str
    dates: str
    projects: Sequence[Project]


@dataclass(frozen=True)
class Certification:
    provider: str
    courses: Sequence[str]


@dataclass(frozen=True)
class Resume:
    person: Person
    contact: Sequence[ContactPoint]
    quick_links: Sequence[Link]
    summary: str
    core_skills: Sequence[Topic]
    technologies: Sequence[Topic]
    experience: Sequence[Job]
    education: Sequence[School]
    certifications: Sequence[Certification]
    professional_development: Sequence[Topic]
    case_studies: Sequence[Project]
    references: str

    @property
    def file_name(self) -> str:
        return f"{self.person.full_name} Resume"
