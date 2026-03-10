from flask import Blueprint, request, jsonify

from app.services.llm_service import detect_intent
from app.services.task_service import (
    create_task,
    get_tasks,
    delete_task,
    update_task
)

intent_routes = Blueprint("intent_routes", __name__)


@intent_routes.route("/intent", methods=["POST"])
def intent():

    data = request.json
    text = data.get("text")

    # Detect intent using LLM
    intent_data = detect_intent(text)

    intent = intent_data.get("intent")

    response_text = ""

    # -------------------------
    # CREATE TASK
    # -------------------------
    if intent == "create_task":

        result = create_task(intent_data)

        if "error" in result:
            response_text = result["error"]
        else:
            response_text = f"Task created: {result['task']}"

    # -------------------------
    # LIST TASKS
    # -------------------------
    elif intent == "list_tasks":

        tasks = get_tasks()

        if not tasks:
            response_text = "You have no tasks"

        else:
            task_list = ", ".join(
                [f"{t['id']} {t['task']}" for t in tasks]
            )

            response_text = f"Your tasks are {task_list}"

    # -------------------------
    # DELETE TASK
    # -------------------------
    elif intent == "delete_task":

        task_id = intent_data.get("task_id")

        result = delete_task(task_id)

        if "error" in result:
            response_text = result["error"]
        else:
            response_text = f"Task {task_id} deleted"

    # -------------------------
    # UPDATE TASK
    # -------------------------
    elif intent == "update_task":

        task_id = intent_data.get("task_id")
        new_task = intent_data.get("task")

        result = update_task(task_id, new_task)

        if "error" in result:
            response_text = result["error"]
        else:
            response_text = f"Task {task_id} updated to {new_task}"

    # -------------------------
    # SMALL TALK
    # -------------------------
    else:

        response_text = intent_data.get(
            "response",
            "Sorry I did not understand"
        )

    return jsonify({
        "intent": intent,
        "response": response_text,
        "data": intent_data
    })