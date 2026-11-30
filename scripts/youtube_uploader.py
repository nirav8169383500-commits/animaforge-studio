import os
import google.auth.transport.requests
import google.oauth2.credentials
import google_auth_oauthlib.flow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
CLIENT_SECRETS_FILE = os.path.join(os.path.dirname(__file__), 'client_secrets.json')
TOKEN_FILE = os.path.join(os.path.dirname(__file__), 'token.json')

def get_authenticated_service():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = google.oauth2.credentials.Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(google.auth.transport.requests.Request())
        else:
            if not os.path.exists(CLIENT_SECRETS_FILE):
                print(f"[YouTubeUploader] Error: {CLIENT_SECRETS_FILE} not found. Skipping live upload.")
                return None
            flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
                CLIENT_SECRETS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())
    return build("youtube", "v3", credentials=creds)

def upload_video(video_path: str, title: str, description: str = ""):
    youtube = get_authenticated_service()
    if not youtube:
        print("[YouTubeUploader] YouTube API service unavailable (missing client_secrets). Skipping upload.")
        return False

    full_description = f"{description}\n\n#Shorts #Coding #DSA #Programming"
    
    body = {
        "snippet": {
            "title": f"{title} #Shorts",
            "description": full_description,
            "tags": ["Shorts", "Coding", "DSA", "Algorithms", "Python", "Programming"],
            "categoryId": "28" # Science & Technology
        },
        "status": {
            "privacyStatus": "public",
            "selfDeclaredMadeForKids": False
        }
    }

    media = MediaFileUpload(video_path, chunksize=-1, resumable=True)
    print(f"[YouTubeUploader] Starting resumable upload for: {title}")
    
    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    )
    
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"[YouTubeUploader] Uploaded {int(status.progress() * 100)}%")
            
    print(f"[YouTubeUploader] Upload complete! Video ID: {response.get('id')}")
    return True

if __name__ == "__main__":
    # Test stub
    pass
