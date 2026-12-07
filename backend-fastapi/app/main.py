"""FastAPI app — Phase 1: content + progress API, no real auth yet.

Run with: uvicorn app.main:app --reload
Docs at:  http://127.0.0.1:8000/docs
"""
import json
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import models, schemas
from .database import get_db

app = FastAPI(title="AI/ML Pivot Learning App — Phase 1 API")

# Permissive CORS for local dev; tighten before deploying.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def _topic_detail_to_out(topic: models.Topic) -> schemas.TopicDetailOut:
    quiz_out = [
        schemas.QuizQuestionOut(
            id=q.id,
            question=q.question,
            options=json.loads(q.options_json),
            explanation=q.explanation,
        )
        for q in topic.quiz_questions
    ]
    snippet_out = None
    if topic.practice_snippet:
        snippet_out = schemas.PracticeSnippetOut(
            instructions=topic.practice_snippet.instructions,
            starter_code=topic.practice_snippet.starter_code,
            solution_code=topic.practice_snippet.solution_code,
        )
    return schemas.TopicDetailOut(
        id=topic.id,
        title=topic.title,
        order=topic.order,
        theory_text=topic.theory_text,
        explanation_text=topic.explanation_text,
        example_code=topic.example_code,
        diagram_svg=topic.diagram_svg,
        practice_snippet=snippet_out,
        quiz_questions=quiz_out,
    )


@app.get("/tracks/{slug}", response_model=schemas.TrackOut)
def get_track(slug: str, db: Session = Depends(get_db)):
    track = db.query(models.Track).filter(models.Track.slug == slug).first()
    if not track:
        raise HTTPException(status_code=404, detail="Track not found")
    return track


@app.get("/topics/{topic_id}", response_model=schemas.TopicDetailOut)
def get_topic(topic_id: int, db: Session = Depends(get_db)):
    topic = db.query(models.Topic).filter(models.Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    return _topic_detail_to_out(topic)


@app.post("/progress/{topic_id}", response_model=schemas.ProgressOut)
def update_progress(topic_id: int, payload: schemas.ProgressUpdateIn, db: Session = Depends(get_db)):
    topic = db.query(models.Topic).filter(models.Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")

    entry = (
        db.query(models.UserProgress)
        .filter(
            models.UserProgress.user_id == payload.user_id,
            models.UserProgress.topic_id == topic_id,
        )
        .first()
    )
    if entry is None:
        entry = models.UserProgress(user_id=payload.user_id, topic_id=topic_id)
        db.add(entry)

    entry.status = payload.status
    if payload.quiz_score is not None:
        entry.quiz_score = payload.quiz_score

    db.commit()
    db.refresh(entry)
    return entry


@app.get("/progress/{user_id}", response_model=list[schemas.ProgressOut])
def get_progress(user_id: str, db: Session = Depends(get_db)):
    return (
        db.query(models.UserProgress)
        .filter(models.UserProgress.user_id == user_id)
        .all()
    )
