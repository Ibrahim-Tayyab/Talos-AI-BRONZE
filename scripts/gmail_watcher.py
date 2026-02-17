"""
Gmail Watcher - Monitors Gmail for important unread emails
Detects important emails and creates action files in Needs_Action folder
"""

import os
import pickle
from pathlib import Path
from datetime import datetime
from typing import List, Dict
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from base_watcher import BaseWatcher

# Gmail API Scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


class GmailWatcher(BaseWatcher):
    """Monitors Gmail for important unread emails"""
    
    def __init__(self, vault_path: str, credentials_path: str, token_path: str = None):
        """
        Initialize Gmail Watcher
        
        Args:
            vault_path: Path to Obsidian vault
            credentials_path: Path to Gmail credentials.json
            token_path: Path to store token (default: same dir as credentials)
        """
        super().__init__(vault_path, check_interval=120)  # Check every 2 minutes
        
        self.credentials_path = Path(credentials_path)
        self.token_path = Path(token_path) if token_path else self.credentials_path.parent / 'token.json'
        self.service = None
        self.processed_ids = set()
        
        # Authenticate and build service
        self._authenticate()
    
    def _authenticate(self):
        """Authenticate with Gmail API"""
        creds = None
        
        # Load existing token
        if self.token_path.exists():
            with open(self.token_path, 'rb') as token:
                creds = pickle.load(token)
        
        # If no valid credentials, authenticate
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                self.logger.info('Refreshing expired Gmail credentials...')
                creds.refresh(Request())
            else:
                self.logger.info('No valid Gmail credentials. Starting OAuth flow...')
                if not self.credentials_path.exists():
                    raise FileNotFoundError(
                        f"Gmail credentials not found at: {self.credentials_path}\n"
                        f"Please download credentials.json from Google Cloud Console"
                    )
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(self.credentials_path), SCOPES
                )
                creds = flow.run_local_server(port=0)
            
            # Save credentials for next run
            with open(self.token_path, 'wb') as token:
                pickle.dump(creds, token)
            self.logger.info(f'Saved Gmail credentials to: {self.token_path}')
        
        # Build Gmail service
        self.service = build('gmail', 'v1', credentials=creds)
        self.logger.info('Gmail API authenticated successfully')
    
    def check_for_updates(self) -> List[Dict]:
        """
        Check Gmail for unread important emails
        
        Returns:
            List of new email message dictionaries
        """
        try:
            # Query for unread important emails
            results = self.service.users().messages().list(
                userId='me',
                q='is:unread is:important',
                maxResults=10
            ).execute()
            
            messages = results.get('messages', [])
            
            # Filter out already processed messages
            new_messages = [
                msg for msg in messages 
                if msg['id'] not in self.processed_ids
            ]
            
            return new_messages
            
        except Exception as e:
            self.logger.error(f'Error checking Gmail: {e}')
            return []
    
    def create_action_file(self, item: Dict) -> Path:
        """
        Create action file for email in Needs_Action folder
        
        Args:
            item: Gmail message dictionary with 'id' key
            
        Returns:
            Path to created file
        """
        try:
            # Fetch full message details
            message = self.service.users().messages().get(
                userId='me',
                id=item['id'],
                format='full'
            ).execute()
            
            # Extract headers
            headers = {
                h['name']: h['value'] 
                for h in message['payload'].get('headers', [])
            }
            
            sender = headers.get('From', 'Unknown Sender')
            subject = headers.get('Subject', 'No Subject')
            date = headers.get('Date', datetime.now().isoformat())
            snippet = message.get('snippet', '')
            
            # Determine priority
            priority = 'high' if 'IMPORTANT' in message.get('labelIds', []) else 'medium'
            
            # Create markdown content
            content = f"""---
type: email
message_id: {item['id']}
from: {sender}
subject: {subject}
received: {date}
priority: {priority}
status: pending
---

## Email Preview

**From:** {sender}  
**Subject:** {subject}  
**Date:** {date}

### Content Snippet

{snippet}

---

## Suggested Actions

- [ ] Read full email
- [ ] Draft reply
- [ ] Forward to relevant party
- [ ] Archive after processing
- [ ] Flag for follow-up

## Notes

*AI Employee detected this as an important email requiring attention.*
"""
            
            # Create unique filename
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            safe_subject = "".join(c for c in subject[:30] if c.isalnum() or c in (' ', '-', '_')).strip()
            filename = f'EMAIL_{timestamp}_{safe_subject}.md'
            filepath = self.needs_action / filename
            
            # Write file
            filepath.write_text(content, encoding='utf-8')
            
            # Mark as processed
            self.processed_ids.add(item['id'])
            
            return filepath
            
        except Exception as e:
            self.logger.error(f'Error creating action file for email {item["id"]}: {e}')
            raise


def main():
    """Main entry point for Gmail Watcher"""
    # Get configuration from environment
    vault_path = os.getenv('VAULT_PATH', r'e:\hackton 0\New folder\AI_Employee_Vault')
    credentials_path = os.getenv('GMAIL_CREDENTIALS_PATH', r'e:\hackton 0\New folder\AI_Employee_Vault\scripts\credentials.json')
    token_path = os.getenv('GMAIL_TOKEN_PATH', r'e:\hackton 0\New folder\AI_Employee_Vault\scripts\token.json')
    
    print("=" * 60)
    print("🔍 Gmail Watcher - AI Employee")
    print("=" * 60)
    print(f"Vault: {vault_path}")
    print(f"Credentials: {credentials_path}")
    print(f"Monitoring for important unread emails...")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    
    # Create and run watcher
    watcher = GmailWatcher(vault_path, credentials_path, token_path)
    watcher.run()


if __name__ == '__main__':
    main()
