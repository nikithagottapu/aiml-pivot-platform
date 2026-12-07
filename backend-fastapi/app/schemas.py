"""Pydantic schemas for request/response shapes."""
from pydantic import BaseModel
from typing import List, Optional


class QuizQuestionOut(BaseModel):
    id: int
    question: str
    options: List[str]
    explanation: str

    class Config:
        from_attributes = True


class QuizAnswerIn(BaseModel):
    question_id: int
    selected_index: int


class PracticeSnippetOut(BaseModel):
    instructions: str
    starter_code: str
    solution_code: str

    class Config:
        from_attributes = True


class TopicSummaryOut(BaseModel):
    id: int
    order: int
    title: str

    class Config:
        from_attributes = True


class TopicDetailOut(BaseModel):
    id: int
    title: str
    order: int
    theory_text: str
    explanation_text: str
    example_code: Optional[str]
    diagram_svg: Optional[str]
    practice_snippet: Optional[PracticeSnippetOut]
    quiz_questions: List[QuizQuestionOut]

    class Config:
        from_attributes = True


class TrackOut(BaseModel):
    id: int
    slug: str
    name: str
    description: Optional[str]
    topics: List[TopicSummaryOut]

    class Config:
        from_attributes = True


class ProgressUpdateIn(BaseModel):
    user_id: str
    status: str  # not_started | in_progress | completed
    quiz_score: Optional[int] = None


class ProgressOut(BaseModel):
    topic_id: int
    status: str
    quiz_score: Optional[int]

    class Config:
        from_attributes = True
