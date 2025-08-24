# models/user.py
# This file defines the Pydantic models for data validation.
from pydantic import BaseModel
from typing import Optional

# Pydantic model for user credentials.
class User(BaseModel):
    username: str
    password: str

# Pydantic model for the JWT token response.
class Token(BaseModel):
    access_token: str
    token_type: str
    expires_in: int
