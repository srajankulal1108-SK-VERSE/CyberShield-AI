
import json
import tomllib
import urllib.request
import urllib.error
from pathlib import Path

# Read the key from Streamlit secrets
secrets_path = Path(".streamlit/secrets.toml")

if not secrets_path.exists():
    print("ERROR: .streamlit/secrets.toml was not found.")
    raise SystemExit(1)

with secrets_path.open("rb") as file:
    secrets = tomllib.load(file)

api_key = secrets.get("google", {}).get(
    "safe_browsing_api_key", ""
).strip()

if not api_key:
    print("ERROR: Google API key is missing.")
    raise SystemExit(1)

print("API key found. Testing Google Safe Browsing...")

api_url = (
    "https://safebrowsing.googleapis.com/v4/"
    "threatMatches:find?key=" + api_key
)

payload = {
    "client": {
        "clientId": "CyberShieldAI",
        "clientVersion": "1.0"
    },
    "threatInfo": {
        "threatTypes": [
            "MALWARE",
            "SOCIAL_ENGINEERING",
            "UNWANTED_SOFTWARE",
            "POTENTIALLY_HARMFUL_APPLICATION"
        ],
        "platformTypes": ["ANY_PLATFORM"],
        "threatEntryTypes": ["URL"],
        "threatEntries": [
            {"url": "https://google.com"}
        ]
    }
}

request = urllib.request.Request(
    api_url,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=15) as response:
        result = json.loads(response.read().decode("utf-8"))

        print("HTTP status:", response.status)

        if result.get("matches"):
            print("Google reported a threat for the test URL.")
        else:
            print("No matching threat reported for the test URL.")

        print("API test successful.")

except urllib.error.HTTPError as error:
    print("HTTP error:", error.code)
    print(error.read().decode("utf-8", errors="replace"))

except Exception as error:
    print("Error:", type(error).__name__, str(error))
