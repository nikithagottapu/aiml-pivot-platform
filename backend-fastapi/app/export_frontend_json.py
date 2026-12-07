"""Exports all seeded track content into the shape the frontend preview expects.

Run with: python -m app.export_frontend_json
Writes tracks.json into the frontend folder, ready to be bundled with the artifact.
Each track's topics carry exampleCode/practice fields only when present, so the
frontend can skip rendering those sections for conceptual topics that have no
code practice (e.g. most of the AI track).
"""
import json
from .database import SessionLocal
from .models import Track


def export():
    db = SessionLocal()
    try:
        tracks = db.query(Track).all()
        if not tracks:
            print("No tracks found, run `python -m app.seed` first.")
            return

        output = []
        for track in tracks:
            topics_out = []
            for topic in sorted(track.topics, key=lambda t: t.order):
                topics_out.append({
                    "id": topic.id,
                    "order": topic.order,
                    "title": topic.title,
                    "theory": topic.theory_text,
                    "explanation": topic.explanation_text,
                    "exampleCode": topic.example_code or "",
                    "diagramSvg": topic.diagram_svg or "",
                    "practiceInstructions": topic.practice_snippet.instructions if topic.practice_snippet else "",
                    "starterCode": topic.practice_snippet.starter_code if topic.practice_snippet else "",
                    "solutionCode": topic.practice_snippet.solution_code if topic.practice_snippet else "",
                    "quiz": [
                        {
                            "q": q.question,
                            "options": json.loads(q.options_json),
                            "correct": q.correct_index,
                            "explanation": q.explanation,
                        }
                        for q in topic.quiz_questions
                    ],
                })

            output.append({
                "slug": track.slug,
                "name": track.name,
                "description": track.description,
                "topics": topics_out,
            })

        out_path = "../frontend/tracks.json"
        with open(out_path, "w") as f:
            json.dump(output, f, indent=2)
        total_topics = sum(len(t["topics"]) for t in output)
        print(f"Exported {len(output)} tracks ({total_topics} topics total) to {out_path}")
    finally:
        db.close()


if __name__ == "__main__":
    export()
