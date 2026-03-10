# ---------------------------------------------
# Conversation memory service
# ---------------------------------------------
# Handles:
# 1. Last task context (delete it, update it)
# 2. Pending command confirmation
# ---------------------------------------------


# -----------------------------
# LAST TASK MEMORY
# -----------------------------

last_task_id = None
last_task_text = None


def set_last_task(task_id, task_text=None):
    """
    Save last created/modified task in memory
    """
    global last_task_id, last_task_text

    last_task_id = task_id
    last_task_text = task_text


def get_last_task():
    """
    Return last task context
    """
    return {"id": last_task_id, "text": last_task_text}


def clear_last_task():
    """
    Reset last task memory
    """
    global last_task_id, last_task_text

    last_task_id = None
    last_task_text = None


# -----------------------------
# PENDING COMMAND MEMORY
# -----------------------------

pending_command = None


def set_pending_command(command_data):
    """
    Save a command that requires confirmation
    Example:
    create task buy milk
    """
    global pending_command

    pending_command = command_data


def get_pending_command():
    """
    Get pending command waiting for confirmation
    """
    return pending_command


def clear_pending_command():
    """
    Clear pending command
    """
    global pending_command

    pending_command = None
