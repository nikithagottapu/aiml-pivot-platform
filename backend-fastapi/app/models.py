"""SQLAlchemy models for the AI/ML pivot learning app.

Schema (Phase 1 — no real auth yet, user_id is a placeholder string):
  Track -> Topic -> PracticeSnippet (1:1-ish) and QuizQuestion (1:many)
  UserProgress links a (placeholder) user to a topic's completion/quiz state.
"""
from sqlalchemy import Column, Integer, String, Text, ForeignKey, ForeignKeyConstraint
from sqlalchemy.orm import relationship
from .database import Base


class Track(Base):
    __tablename__ = "tracks"

    id = Column(Integer, primary_key=True, index=True)
    slug = Column(String, unique=True, index=True, nullable=False)   # e.g. "python"
    name = Column(String, nullable=False)                           # e.g. "Python"
    description = Column(Text, nullable=True)

    topics = relationship("Topic", back_populates="track", order_by="Topic.order")


class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True)
    track_id = Column(Integer, ForeignKey("tracks.id"), nullable=False)
    order = Column(Integer, nullable=False, default=0)
    title = Column(String, nullable=False)
    theory_text = Column(Text, nullable=False)        # formal/concise theory
    explanation_text = Column(Text, nullable=False)   # simple explanation, prose only
    example_code = Column(Text, nullable=True)        # separate runnable example snippet
    diagram_svg = Column(Text, nullable=True)         # optional inline SVG diagram

    track = relationship("Track", back_populates="topics")
    practice_snippet = relationship(
        "PracticeSnippet", back_populates="topic", uselist=False,
        cascade="all, delete-orphan",
    )
    quiz_questions = relationship(
        "QuizQuestion", back_populates="topic", cascade="all, delete-orphan"
    )
    progress_entries = relationship(
        "UserProgress", back_populates="topic", cascade="all, delete-orphan"
    )


class PracticeSnippet(Base):
    __tablename__ = "practice_snippets"

    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False, unique=True)
    instructions = Column(Text, nullable=False)
    starter_code = Column(Text, nullable=False)
    solution_code = Column(Text, nullable=False)

    topic = relationship("Topic", back_populates="practice_snippet")


class QuizQuestion(Base):
    __tablename__ = "quiz_questions"

    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)
    question = Column(Text, nullable=False)
    options_json = Column(Text, nullable=False)   # JSON-encoded list[str]
    correct_index = Column(Integer, nullable=False)
    explanation = Column(Text, nullable=False)

    topic = relationship("Topic", back_populates="quiz_questions")


class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, nullable=False, index=True)   # placeholder until real auth lands
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)
    status = Column(String, nullable=False, default="not_started")  # not_started/in_progress/completed
    quiz_score = Column(Integer, nullable=True)

    topic = relationship("Topic", back_populates="progress_entries")

    __table_args__ = (
        ForeignKeyConstraint(["topic_id"], ["topics.id"]),
    )
