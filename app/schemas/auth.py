from pydantic import BaseModel, EmailStr, validator


class SignUp(BaseModel):
    username: str
    email: EmailStr
    password: str
    confirm_password: str

    @validator("confirm_password")
    def validate_passwords(cls, v, values):
        if values.get("password") != v:
            raise ValueError("Passwords do not match")
        return v


class SignIn(BaseModel):
    email: EmailStr
    password: str
