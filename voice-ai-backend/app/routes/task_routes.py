from flask import Blueprint, request, jsonify

from app.services.task_service import (
    get_tasks,
    create_task,
    delete_task,
    update_task,
    complete_task,
    search_tasks,
    get_completed_tasks,
    get_pending_tasks,
)

task_routes = Blueprint("task_routes", __name__)


# -----------------------------
# Get All Tasks
# -----------------------------
@task_routes.route("/tasks", methods=["GET"])
def get_all_tasks():

    try:

        tasks = get_tasks()

        return jsonify({"success": True, "tasks": tasks})

    except Exception as e:

        return jsonify({"success": False, "error": str(e)}), 500


# -----------------------------
# Create Task
# -----------------------------
@task_routes.route("/tasks", methods=["POST"])
def add_task():

    try:

        data = request.json

        if not data:
            return jsonify({"success": False, "error": "No task data provided"}), 400

        result = create_task(data)

        if "error" in result:
            return jsonify({"success": False, "error": result["error"]}), 400

        return jsonify({"success": True, "task": result})

    except Exception as e:

        return jsonify({"success": False, "error": str(e)}), 500


# -----------------------------
# Delete Task
# -----------------------------
@task_routes.route("/tasks/<int:task_id>", methods=["DELETE"])
def remove_task(task_id):

    try:

        result = delete_task(task_id)

        if "error" in result:
            return jsonify({"success": False, "error": result["error"]}), 404

        return jsonify({"success": True, "result": result})

    except Exception as e:

        return jsonify({"success": False, "error": str(e)}), 500


# -----------------------------
# Update Task
# -----------------------------
@task_routes.route("/tasks/<int:task_id>", methods=["PUT"])
def update_existing_task(task_id):

    try:

        data = request.json

        if not data:
            return jsonify({"success": False, "error": "No update data provided"}), 400

        new_task = data.get("task")

        result = update_task(task_id, new_task)

        if "error" in result:
            return jsonify({"success": False, "error": result["error"]}), 400

        return jsonify({"success": True, "result": result})

    except Exception as e:

        return jsonify({"success": False, "error": str(e)}), 500


# -----------------------------
# Complete Task
# -----------------------------
@task_routes.route("/tasks/<int:task_id>/complete", methods=["PUT"])
def complete_task_route(task_id):

    try:

        result = complete_task(task_id)

        if "error" in result:
            return jsonify({"success": False, "error": result["error"]}), 404

        return jsonify({"success": True, "result": result})

    except Exception as e:

        return jsonify({"success": False, "error": str(e)}), 500


# -----------------------------
# Search Tasks
# -----------------------------
@task_routes.route("/tasks/search", methods=["GET"])
def search_tasks_route():

    try:

        query = request.args.get("query")

        if not query:
            return jsonify({"success": False, "error": "Search query required"}), 400

        results = search_tasks(query)

        return jsonify({"success": True, "tasks": results})

    except Exception as e:

        return jsonify({"success": False, "error": str(e)}), 500


# -----------------------------
# Get Completed Tasks
# -----------------------------
@task_routes.route("/tasks/completed", methods=["GET"])
def completed_tasks():

    try:

        tasks = get_completed_tasks()

        return jsonify({"success": True, "tasks": tasks})

    except Exception as e:

        return jsonify({"success": False, "error": str(e)}), 500


# -----------------------------
# Get Pending Tasks
# -----------------------------
@task_routes.route("/tasks/pending", methods=["GET"])
def pending_tasks():

    try:

        tasks = get_pending_tasks()

        return jsonify({"success": True, "tasks": tasks})

    except Exception as e:

        return jsonify({"success": False, "error": str(e)}), 500
