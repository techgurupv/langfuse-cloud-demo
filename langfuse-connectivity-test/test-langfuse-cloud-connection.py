
import os

from dotenv import load_dotenv
from langfuse import get_client

# Step 1: Load credentials from the .env file.
load_dotenv()

# Step 2: Check the required configuration.
required_variables = [
    "LANGFUSE_PUBLIC_KEY",
    "LANGFUSE_SECRET_KEY",
    "LANGFUSE_BASE_URL",
]

missing = [
    name for name in required_variables
    if not os.getenv(name)
]

if missing:
    raise RuntimeError(
        f"Missing environment variables: {missing}"
    )

# Step 3: Initialize the Langfuse client.
langfuse = get_client()

# Step 4: Verify authentication.
is_authenticated = langfuse.auth_check()

print("Cloud URL:", os.getenv("LANGFUSE_BASE_URL"))
print("Authentication successful:", is_authenticated)

if not is_authenticated:
    raise RuntimeError(
        "Langfuse Cloud authentication failed."
    )
