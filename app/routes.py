from fastapi import APIRouter, HTTPException
from bson import ObjectId
from app.database import sessions_collection, questions_collection
from app.adaptive_engine import get_next_question, update_ability
from app.models import AnswerSubmission
from app.ai_service import generate_study_plan

router = APIRouter()


@router.post("/start-session")
def start_session():

    session = {
        "ability": 0.5,
        "answered": [],
        "topics_wrong": []
    }

    result = sessions_collection.insert_one(session)

    return {"session_id": str(result.inserted_id)}


@router.get("/next-question/{session_id}")
def next_question(session_id: str):

    session = sessions_collection.find_one({"_id": ObjectId(session_id)})

    if not session:
        raise HTTPException(404, "Session not found")

    ability = session["ability"]

    question = get_next_question(ability)

    if not question:
        raise HTTPException(404, "No questions available")

    return {
        "question_id": str(question["_id"]),
        "question": question["question"],
        "options": question["options"],
        "difficulty": question["difficulty"]
    }


@router.post("/submit-answer")
def submit_answer(data: AnswerSubmission):

    session = sessions_collection.find_one(
        {"_id": ObjectId(data.session_id)}
    )

    question = questions_collection.find_one(
        {"_id": ObjectId(data.question_id)}
    )

    correct = data.answer == question["correct_answer"]

    ability = update_ability(session["ability"], correct)

    topics_wrong = session.get("topics_wrong", [])

    if not correct:
        topics_wrong.append(question["topic"])

    sessions_collection.update_one(
        {"_id": ObjectId(data.session_id)},
        {
            "$set": {"ability": ability},
            "$push": {"answered": data.question_id},
            "$set": {"topics_wrong": topics_wrong}
        }
    )

    return {
        "correct": correct,
        "new_ability": ability
    }


@router.get("/study-plan/{session_id}")
def study_plan(session_id: str):

    session = sessions_collection.find_one(
        {"_id": ObjectId(session_id)}
    )

    weak_topics = list(set(session.get("topics_wrong", [])))

    ability = session["ability"]

    plan = generate_study_plan(weak_topics, ability)

    return {"study_plan": plan}