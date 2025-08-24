# # security.py
# from fastapi import Depends, HTTPException, status
# from fastapi.security import HTTPBasic, HTTPBasicCredentials
# from passlib.context import CryptContext
# import secrets
# import os

# security = HTTPBasic()
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# # Hash your "real" password once and store it
# # This is only done once, not every request
# def get_password_hash(password: str) -> str:
#     return pwd_context.hash(password)
# # # Use this to verify the password
# def verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)

# # Replace with your hashed password
# # Run `print(get_password_hash("your-password"))` to get this
# stored_username = os.getenv('DB_USER')
# stored_password_hash = "$2b$12$G.fL.QZF7IQ19nuK4a.wieHTlhCtRejt5uh3hQdbPYy7YNZ8V5PqG"  # bcrypt of "your-password"

# def get_api_key(credentials: HTTPBasicCredentials = Depends(security)):
#     correct_username = secrets.compare_digest(credentials.username, stored_username)
#     correct_password = verify_password(credentials.password, stored_password_hash)
#     if not (correct_username and correct_password):
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Invalid credentials",
#             headers={"WWW-Authenticate": "Basic"},
#         )
#     return credentials.username
from passlib.context import CryptContext

# Create the same password context as in your auth.py file
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# The plain text password you want to hash
plain_text_password = "prettypassword"

# Use the hash() method to generate a hashed version
hashed_password = pwd_context.hash(plain_text_password)

# Print the result
print(f"Plain text password: {plain_text_password}")
print(f"Hashed password: {hashed_password}")

# You can also verify it just to be sure
is_verified = pwd_context.verify(plain_text_password, hashed_password)
print(f"Does the plain text match the hash? {is_verified}")