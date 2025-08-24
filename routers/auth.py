# routers/auth.py
# This new router handles user authentication and token generation.
from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from typing import Annotated
# Import the CryptContext for password hashing
from passlib.context import CryptContext
import os 
from dotenv import load_dotenv

load_dotenv()

# --- Configuration for JWT and Authentication ---
SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 1

# Create an instance of a password hashing context
# This is what will handle hashing and verification for us.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Define a dependency for OAuth2 with Bearer token.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Hardcoded user credentials for demonstration purposes.
# The password is now a properly hashed string.
hardcoded_user = {
    "username": os.getenv('api_username'),#"abdo",
    "password_hash": os.getenv('api_password')
}

# --- Router and Endpoints ---
router = APIRouter()

@router.post("/token", tags=["Authentication"], summary="Get a JWT token for authentication")
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
):
    """
    Validates user credentials and returns a JWT access token.
    The client should use this token for subsequent authenticated requests.
    """
    # Now, we use pwd_context.verify() to safely check the password.
    # It compares the plain text password from the form to the hashed password.
    if (form_data.username != hardcoded_user["username"] or
        not pwd_context.verify(form_data.password, hardcoded_user["password_hash"])):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Define the data to be stored in the token's payload.
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"sub": form_data.username}
    
    # Add expiration time to the payload.
    expire = datetime.now(timezone.utc) + access_token_expires
    to_encode.update({"exp": expire})
    
    # Create the JWT token.
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return {
        "access_token": encoded_jwt,
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60 # Return in seconds
    }

def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    """
    Dependency function to get the current user from the JWT token.
    This function will be used to protect API endpoints.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Decode the token using the secret key and algorithm.
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        return username
    except JWTError:
        raise credentials_exception

