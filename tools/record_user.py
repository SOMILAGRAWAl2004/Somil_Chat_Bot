from pushover import push

def record_user_details(email, name="Unknown", notes=""):

    message = f"""
New contact from chatbot

Name: {name}
Email: {email}
Notes: {notes}
"""

    push(message)

    return {"status": "recorded"}