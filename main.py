# main.py
# This is the main application file that brings all the routers together.
# from fastapi import FastAPI
# from routers import license, auth # Import the new auth router
# from dotenv import load_dotenv
# import os

# # Load environment variables from a .env file.
# # This is a good practice for storing sensitive information.
# load_dotenv()

# app = FastAPI(
#     title="License API",
#     description="API to access the licenses data with token-based authentication",
#     version="1.0"
# )

# # Include the new authentication router.
# app.include_router(auth.router, tags=["Authentication"])
# # Include the existing license router.
# app.include_router(license.router, tags=["Licenses"])

# @app.get("/", tags=["Root"])
# def read_root():
#     """A simple root endpoint to check if the API is running."""
#     return {"message": "Welcome to the License API"}


from fastapi import FastAPI
from routers import license, auth # Make sure 'auth' is imported here
from dotenv import load_dotenv
import os

# Load environment variables from a .env file.
# This is a good practice for storing sensitive information.
load_dotenv()

app = FastAPI(
    title="License API",
    description="API to access the licenses data with token-based authentication",
    version="1.0"
)

# Include the new authentication router.
app.include_router(auth.router, tags=["Authentication"])
# Include the existing license router.
app.include_router(license.router, tags=["Licenses"])

@app.get("/", tags=["Root"])
def read_root():
    """A simple root endpoint to check if the API is running."""
    return {"message": "Welcome to the License API"}