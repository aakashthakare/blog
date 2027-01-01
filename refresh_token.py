import os
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/blogger"]


def main():
    client_config = {
        "installed": {
            "client_id": os.environ["CLIENT_ID"],
            "client_secret": os.environ["CLIENT_SECRET"],
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "redirect_uris": ["http://localhost:8080/"],
        }
    }

    flow = InstalledAppFlow.from_client_config(client_config, SCOPES)
    creds = flow.run_local_server(port=8080, access_type="offline", prompt="consent")

    token_path = Path(os.environ.get("TOKEN_FILE", "token.json"))
    token_path.write_text(creds.to_json(), encoding="utf-8")
    print(f"Saved valid token to {token_path}")


if __name__ == "__main__":
    main()