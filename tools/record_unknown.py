from pushover import push

def record_unknown_question(question):

    push(f"Unknown question received:\n{question}")

    return {"status": "logged"}