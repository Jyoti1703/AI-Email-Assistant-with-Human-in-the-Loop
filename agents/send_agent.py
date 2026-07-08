def send_email(state):

    print("=" * 50)
    print("EMAIL SENT")
    print("=" * 50)

    print("Subject:")
    print(state["subject"])

    print()

    print("Body:")
    print(state["body"])

    return {
        "status": "Email Sent Successfully"
    }