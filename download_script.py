from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="sshleifer/distilbart-cnn-12-6",
    revision="refs/pr/21",
    local_dir="./Models/distilbart",
    allow_patterns=["*.json", "*.txt", "*.safetensors"]
)