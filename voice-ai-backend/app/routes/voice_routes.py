from flask import Blueprint, request, jsonify
import os
import re

from app.utils.audio_utils import save_audio
from app.utils.date_utils import extract_due_date
from app.services.whisper_service import transcribe_audio
from app.services.llm_service import detect_intent
from app.services.task_service import (
    create_task,
    get_tasks,
    delete_task,
    update_task,
    complete_task,
    search_tasks,
    get_completed_tasks,
    get_pending_tasks,
)
from app.services.tts_service import generate_voice
from app.services.memory_service import (
    set_last_task,
    get_last_task,
    set_pending_command,
    get_pending_command,
    clear_pending_command,
)

voice_routes = Blueprint("voice_routes", __name__)

UPLOAD_FOLDER = "uploads"


@voice_routes.route("/voice/upload", methods=["POST"])
def upload_voice():

    file_path = None

    try:

        if "audio" not in request.files:
            return jsonify({"success": False, "error": "No audio file provided"}), 400

        audio_file = request.files["audio"]

        # Save audio
        file_path = save_audio(audio_file, UPLOAD_FOLDER)

        print("AUDIO FILE SAVED:", file_path)

        # ---------------------------------
        # SPEECH TO TEXT
        # ---------------------------------

        text = transcribe_audio(file_path)

        print("TRANSCRIBED TEXT:", text)

        if not text or not text.strip():

            response_text = "I couldn't hear anything clearly. Please try again."

            audio_path = generate_voice(response_text)

            return jsonify(
                {
                    "success": True,
                    "transcript": "",
                    "intent": "none",
                    "response_text": response_text,
                    "tasks": [],
                    "audio_url": audio_path,
                }
            )

        # ---------------------------------
        # TEXT CLEANING
        # ---------------------------------

        text_lower = re.sub(r"[^\w\s]", "", text.lower())
        text_lower = re.sub(r"\s+", " ", text_lower).strip()

        # ---------------------------------
        # CONFIRMATION SYSTEM
        # ---------------------------------

        pending = get_pending_command()

        if pending:

            if text_lower in ["yes", "yeah", "confirm", "do it"]:

                intent = pending["intent"]
                intent_data = pending["data"]

                clear_pending_command()

            elif text_lower in ["no", "cancel", "stop"]:

                clear_pending_command()

                response_text = "Okay, command cancelled."

                audio_path = generate_voice(response_text)

                return jsonify(
                    {
                        "success": True,
                        "transcript": text,
                        "intent": "cancel",
                        "response_text": response_text,
                        "tasks": [],
                        "audio_url": audio_path,
                    }
                )

            else:

                response_text = "Please say yes to confirm or no to cancel."

                audio_path = generate_voice(response_text)

                return jsonify(
                    {
                        "success": True,
                        "transcript": text,
                        "intent": "confirmation_pending",
                        "response_text": response_text,
                        "tasks": [],
                        "audio_url": audio_path,
                    }
                )

        corrections = {
            "so task": "show tasks",
            "task list": "list tasks",
            "fast task": "first task",
            "first tasks": "first task",
            "last tasks": "last task",
            "delete tasks": "delete task",
            "complete tasks": "complete task",
            "show task": "show tasks",
        }

        for wrong, correct in corrections.items():
            text_lower = text_lower.replace(wrong, correct)

        response_text = ""
        tasks_data = []
        intent = "unknown"
        intent_data = {}

        # Cache tasks
        tasks_cache = sorted(get_tasks() or [], key=lambda x: x["id"])

        # ---------------------------------
        # SMART RULE ENGINE
        # ---------------------------------

        # ---------------------------------
        # CONTEXT COMMANDS (delete it, complete it, update it)
        # ---------------------------------

        if intent == "unknown":

            last_task = get_last_task()

            if last_task:

                if "delete it" in text_lower or "remove it" in text_lower:

                    intent = "delete_task"
                    intent_data["task_id"] = last_task["id"]

                elif "complete it" in text_lower:

                    intent = "complete_task"
                    intent_data["task_id"] = last_task["id"]

                elif "update it to" in text_lower:

                    match = re.search(r"update it to (.+)", text_lower)

                    if match:

                        intent = "update_task"
                        intent_data["task_id"] = last_task["id"]
                        intent_data["task"] = match.group(1).strip()

        # DELETE LAST TASK USING MEMORY
        if intent == "unknown":

            if "delete last task" in text_lower or "delete the last task" in text_lower:

                last = get_last_task()

                if last and last.get("id"):
                    intent = "delete_task"
                    intent_data["task_id"] = last["id"]

        # COMPLETE LAST TASK USING MEMORY
        if intent == "unknown":

            if (
                "complete last task" in text_lower
                or "complete the last task" in text_lower
            ):

                last = get_last_task()

                if last and last.get("id"):
                    intent = "complete_task"
                    intent_data["task_id"] = last["id"]

        # COMPLETE TASK
        if intent == "unknown":

            match = re.search(
                r"(complete|finish|mark)\s+(?:task\s+)?(\d+|first|last)", text_lower
            )

            if match:

                intent = "complete_task"

                task_ref = match.group(2)

                if task_ref.isdigit():

                    intent_data["task_id"] = int(task_ref)

                else:

                    if tasks_cache:

                        if task_ref == "first":
                            intent_data["task_id"] = tasks_cache[0]["id"]

                        elif task_ref == "last":
                            intent_data["task_id"] = tasks_cache[-1]["id"]

        # UPDATE TASK
        if intent == "unknown":

            match = re.search(r"(update|edit)\s+task\s+(\d+)\s+(.+)", text_lower)

            if match:

                intent = "update_task"
                intent_data["task_id"] = int(match.group(2))
                intent_data["task"] = match.group(3).strip()

        # LIST TASKS
        if intent == "unknown":

            if re.search(
                r"(show|list|display|tell|my|what).*task", text_lower
            ) or text_lower in ["tasks", "task list", "show tasks", "my tasks"]:

                intent = "list_tasks"

        # SEARCH TASK
        if intent == "unknown":

            match = re.search(r"(find|search)\s+(?:task\s+)?(.+)", text_lower)

            if match:

                intent = "search_task"
                intent_data["query"] = match.group(2).strip()

        # FILTER TASKS
        if intent == "unknown":

            if "show completed" in text_lower or "completed tasks" in text_lower:

                intent = "show_completed"

            elif "show pending" in text_lower or "pending tasks" in text_lower:

                intent = "show_pending"

        # CREATE TASK
        if intent == "unknown":

            match = re.search(
                r"(create|add|remember|remind)\s+(?:a\s+)?(?:task\s+)?(.+)", text_lower
            )

            if match:

                intent = "create_task"
                intent_data["task"] = match.group(2).strip()

        # ---------------------------------
        # NATURAL LANGUAGE TASK
        # ---------------------------------

        if intent == "unknown":

            if re.search(
                r"(buy|call|email|schedule|meet|pay|remind|send|prepare)", text_lower
            ) and not re.search(r"(delete|remove|complete|show|list)", text_lower):

                intent = "create_task"
                intent_data["task"] = text_lower

        # ---------------------------------
        # SMART SHORT COMMANDS
        # ---------------------------------

        if intent == "unknown":

            if text_lower in ["tasks", "my tasks", "show tasks"]:
                intent = "list_tasks"

            elif text_lower.startswith("delete"):

                match = re.search(r"\d+", text_lower)

                if match:
                    intent = "delete_task"
                    intent_data["task_id"] = int(match.group())

            elif text_lower.startswith("complete"):

                match = re.search(r"\d+", text_lower)

                if match:
                    intent = "complete_task"
                    intent_data["task_id"] = int(match.group())

        # ---------------------------------
        # LLM FALLBACK
        # ---------------------------------

        if intent == "unknown":

            try:

                intent_data = detect_intent(text)

                if intent_data:
                    intent = intent_data.get("intent", "unknown")

            except Exception as llm_error:

                print("LLM ERROR:", llm_error)

        print(f"[VOICE] Text: {text} | Clean: {text_lower} | Intent: {intent}")

        # ---------------------------------
        # CONFIRMATION BEFORE ACTION
        # ---------------------------------

        if (
            intent in ["create_task", "delete_task", "update_task", "complete_task"]
            and not pending
        ):

            set_pending_command(
                {
                    "intent": intent,
                    "data": intent_data,
                }
            )

            if intent == "create_task":

                response_text = f"Did you mean create task {intent_data.get('task')}? Say yes to confirm."

            else:

                response_text = "Please say yes to confirm this action."

            audio_path = generate_voice(response_text)

            return jsonify(
                {
                    "success": True,
                    "transcript": text,
                    "intent": "confirmation",
                    "response_text": response_text,
                    "tasks": [],
                    "audio_url": audio_path,
                }
            )

        # ---------------------------------
        # CREATE TASK
        # ---------------------------------

        if intent == "create_task":

            task_name = intent_data.get("task")

            if not task_name:

                response_text = "Please say the task name"

            else:

                task_name = task_name.strip()

                due_date = None

                try:

                    due_result = extract_due_date(task_name)

                    if due_result:
                        due_date, task_name = due_result

                except Exception as date_error:

                    print("DATE PARSE ERROR:", date_error)

                result = create_task({"task": task_name, "due_date": due_date})

                if result and result.get("id"):
                    set_last_task(result["id"], task_name)

                response_text = f"Your task '{task_name}' has been created"

        # ---------------------------------
        # LIST TASKS
        # ---------------------------------

        elif intent == "list_tasks":

            tasks = tasks_cache

            tasks_data = tasks

            if not tasks:

                response_text = "You have no tasks"

            else:

                formatted_tasks = [
                    (
                        f"Task {t['id']} {t['task']}"
                        if not t.get("due_date")
                        else f"Task {t['id']} {t['task']} due {t['due_date']}"
                    )
                    for t in tasks
                ]

                response_text = "Your tasks are " + ", ".join(formatted_tasks)

        # ---------------------------------
        # SEARCH TASK
        # ---------------------------------

        elif intent == "search_task":

            query = intent_data.get("query")

            results = search_tasks(query)

            tasks_data = results

            if not results:

                response_text = f"No tasks found for {query}"

            else:

                formatted = [f"Task {t['id']} {t['task']}" for t in results]

                response_text = "I found these tasks: " + ", ".join(formatted)

        # ---------------------------------
        # SHOW COMPLETED
        # ---------------------------------

        elif intent == "show_completed":

            results = get_completed_tasks()

            tasks_data = results

            if not results:

                response_text = "You have no completed tasks"

            else:

                formatted = [f"Task {t['id']} {t['task']}" for t in results]

                response_text = "Your completed tasks are " + ", ".join(formatted)

        # ---------------------------------
        # SHOW PENDING
        # ---------------------------------

        elif intent == "show_pending":

            results = get_pending_tasks()

            tasks_data = results

            if not results:

                response_text = "You have no pending tasks"

            else:

                formatted = [f"Task {t['id']} {t['task']}" for t in results]

                response_text = "Your pending tasks are " + ", ".join(formatted)

        # ---------------------------------
        # DELETE TASK
        # ---------------------------------

        elif intent == "delete_task":

            task_id = intent_data.get("task_id")

            if not task_id:

                response_text = "Please specify the task id"

            else:

                result = delete_task(task_id)

                if result and not result.get("error"):

                    response_text = f"Task {task_id} has been deleted"

                else:
                    response_text = "Task not found"

        # ---------------------------------
        # UPDATE TASK
        # ---------------------------------

        elif intent == "update_task":

            task_id = intent_data.get("task_id")
            new_task = intent_data.get("task")

            if not task_id or not new_task:

                response_text = "Please say update task number and new text"

            else:

                result = update_task(task_id, new_task)

                if result and not result.get("error"):
                    response_text = f"Task {task_id} updated to {new_task}"
                else:
                    response_text = "Task not found"

        # ---------------------------------
        # COMPLETE TASK
        # ---------------------------------

        elif intent == "complete_task":

            task_id = intent_data.get("task_id")

            if not task_id:

                response_text = "Please specify the task id"

            else:

                result = complete_task(task_id)

                if result and not result.get("error"):
                    response_text = f"Task {task_id} marked as completed"
                else:
                    response_text = "Task not found"

        # ---------------------------------
        # UNKNOWN COMMAND
        # ---------------------------------

        else:

            response_text = (
                "Sorry, I didn't understand that command. "
                "You can say create task buy milk, show tasks, delete task 2, "
                "complete task 3, find task milk."
            )

        # ---------------------------------
        # GENERATE TTS
        # ---------------------------------

        try:
            audio_path = generate_voice(response_text)
        except Exception as e:
            print("TTS ERROR:", e)
            audio_path = None

        return jsonify(
            {
                "success": True,
                "transcript": text,
                "intent": intent,
                "response_text": response_text,
                "tasks": tasks_data,
                "audio_url": audio_path,
            }
        )

    except Exception as e:

        print("VOICE ROUTE ERROR:", str(e))

        return (
            jsonify(
                {
                    "success": False,
                    "error": "Voice processing failed",
                    "details": str(e),
                }
            ),
            500,
        )

    finally:

        if file_path and os.path.exists(file_path):
            os.remove(file_path)
