#!/usr/bin/env python3
"""
Gmail OAuth authentication helper.
Usage: python gmail_auth.py /path/to/credentials.json
"""

import argparse
import os
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.modify'
]


def authenticate(credentials_path: str, token_path: str = None):
    """
    Authenticate with Gmail API and save token.

    Args:
        credentials_path: Path to OAuth credentials.json from Google Cloud
        token_path: Path to save/load token (defaults to same dir as credentials)
    """
    creds_path = Path(credentials_path)

    if not creds_path.exists():
        print(f"Error: Credentials file not found at {credentials_path}")
        print("\nTo get credentials:")
        print("1. Go to https://console.cloud.google.com/")
        print("2. Create a new project or select existing")
        print("3. Enable Gmail API")
        print("4. Create OAuth 2.0 credentials (Desktop app)")
        print("5. Download credentials.json")
        return None

    if token_path is None:
        token_path = creds_path.parent / 'token.json'
    else:
        token_path = Path(token_path)

    creds = None

    # Load existing token
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
        print(f"Loaded existing token from {token_path}")

    # Refresh or create new token
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Refreshing expired token...")
            creds.refresh(Request())
        else:
            print("Starting OAuth flow...")
            print("A browser window will open for authentication.")
            flow = InstalledAppFlow.from_client_secrets_file(
                str(creds_path), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save token
        with open(token_path, 'w') as f:
            f.write(creds.to_json())
        print(f"Token saved to {token_path}")

    print("\n✅ Authentication successful!")
    print(f"\nAdd these to your environment:")
    print(f'export GMAIL_CREDENTIALS="{creds_path.absolute()}"')
    print(f'export GMAIL_TOKEN="{token_path.absolute()}"')

    return creds


def verify_connection(creds):
    """Verify the connection works by fetching profile."""
    from googleapiclient.discovery import build

    try:
        service = build('gmail', 'v1', credentials=creds)
        profile = service.users().getProfile(userId='me').execute()
        print(f"\n📧 Connected as: {profile['emailAddress']}")
        print(f"   Messages: {profile['messagesTotal']}")
        print(f"   Threads: {profile['threadsTotal']}")
        return True
    except Exception as e:
        print(f"\n❌ Connection verification failed: {e}")
        return False


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Gmail OAuth authentication')
    parser.add_argument('credentials', help='Path to credentials.json')
    parser.add_argument('--token', help='Path to save token.json', default=None)
    parser.add_argument('--verify', action='store_true', help='Verify connection')

    args = parser.parse_args()

    creds = authenticate(args.credentials, args.token)

    if creds and args.verify:
        verify_connection(creds)
