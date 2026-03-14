from app.database import questions_collection
import random

def get_next_question(ability):

    questions = list(questions_collection.find())

    if not questions:
        return None

    # choose question closest to ability
    closest = min(
        questions,
        key=lambda q: abs(q["difficulty"] - ability)
    )

    return closest


def update_ability(current_ability, correct):

    if correct:
        current_ability += 0.1
    else:
        current_ability -= 0.1

    # clamp between 0.1 and 1.0
    current_ability = max(0.1, min(1.0, current_ability))

    return current_ability