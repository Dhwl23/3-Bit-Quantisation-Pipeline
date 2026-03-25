from huggingface_hub import snapshot_download, login
import os

# 1. Log in (If you haven't already in this terminal session)
# You can also use login(token="your_token_here")
login()

model_id = "meta-llama/Llama-3.2-1B"

print(f"Resuming download for {model_id}...")

# 2. This is the core function the CLI uses internally
# It will check your 2.3G cache and only fetch the remaining bits.
path = snapshot_download(
    repo_id=model_id,
    allow_patterns=["*.safetensors", "*.json", "*.txt"], # Only get what we need
    resume_download=True,
    local_files_only=False
)

print(f"\nSuccess! Model is fully downloaded at: {path}")