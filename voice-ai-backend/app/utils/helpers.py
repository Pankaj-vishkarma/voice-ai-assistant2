import uuid

def generate_id():
    return str(uuid.uuid4())


def success_response(data):

    return {
        "status": "success",
        "data": data
    }


def error_response(message):

    return {
        "status": "error",
        "message": message
    }