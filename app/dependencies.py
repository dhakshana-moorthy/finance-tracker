from .database import SessionLocal

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def role_required(required_roles):
    def wrapper(user_role: str):
        if user_role not in required_roles:
            raise Exception("Unauthorized")
    return wrapper