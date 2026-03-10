import requests
import json
import re
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

OLLAMA_URL = "http://localhost:11434/api/generate"

# Reuse HTTP session (faster)
session = requests.Session()
retries = Retry(total=3, backoff_factor=0.5)
adapter = HTTPAdapter(max_retries=retries)

session.mount("http://", adapter)
session.mount("https://", adapter)


def detect_intent(text):

    prompt = f"""
You are an intent detection system for a voice assistant.

Your job is to extract the intent and parameters from the user command.

IMPORTANT RULES:
- Return STRICT JSON only
- Do not add explanations
- Do not add markdown
- Do not hallucinate fields

Supported intents:
create_task
list_tasks
delete_task
update_task
complete_task
small_talk

Return JSON schema:

{{
 "intent": "",
 "task": null,
 "task_id": null,
 "due_date": null
}}

Examples:

Command: "create task buy milk"
Response:
{{"intent":"create_task","task":"buy milk"}}

Command: "show my tasks"
Response:
{{"intent":"list_tasks"}}

Command: "delete task 2"
Response:
{{"intent":"delete_task","task_id":2}}

Command: "complete task 1"
Response:
{{"intent":"complete_task","task_id":1}}

Command: "update task 2 buy milk and bread"
Response:
{{"intent":"update_task","task_id":2,"task":"buy milk and bread"}}

Command: "{text}"

Return JSON only.
"""

    try:

        response = session.post(
            OLLAMA_URL,
            json={
                "model": "phi:latest",
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0, "num_predict": 80},
            },
            timeout=15,
        )

        try:
            data = response.json()
        except Exception:
            return {
                "intent": "small_talk",
                "task": None,
                "task_id": None,
                "due_date": None,
            }

        raw_output = data.get("response", "").strip()

        # Remove markdown formatting
        raw_output = raw_output.replace("```json", "").replace("```", "").strip()

        # Extract JSON safely
        json_match = re.search(r"\{[\s\S]*\}", raw_output)

        if json_match:
            raw_output = json_match.group()

        result = json.loads(raw_output)

        # ---------- SAFETY VALIDATION ----------
        allowed_intents = {
            "create_task",
            "list_tasks",
            "delete_task",
            "update_task",
            "complete_task",
            "small_talk",
        }

        intent = result.get("intent")

        if intent not in allowed_intents:
            intent = "small_talk"

        result = {
            "intent": intent,
            "task": result.get("task"),
            "task_id": result.get("task_id"),
            "due_date": result.get("due_date"),
        }

        return result

    except Exception as e:

        print("LLM ERROR:", str(e))

        return {"intent": "small_talk", "task": None, "due_date": None, "task_id": None}
