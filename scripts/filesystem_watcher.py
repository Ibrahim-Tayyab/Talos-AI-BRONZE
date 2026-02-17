"""
File System Watcher - Monitors Inbox folder for new files
Detects dropped files and creates action files with metadata
"""

import os
import shutil
from pathlib import Path
from datetime import datetime
from typing import List
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileCreatedEvent
from base_watcher import BaseWatcher


class InboxFileHandler(FileSystemEventHandler):
    """Handler for file system events in Inbox folder"""
    
    def __init__(self, watcher_instance):
        """
        Initialize handler
        
        Args:
            watcher_instance: Reference to FileSystemWatcher instance
        """
        super().__init__()
        self.watcher = watcher_instance
    
    def on_created(self, event: FileCreatedEvent):
        """
        Called when a file is created in Inbox
        
        Args:
            event: File creation event
        """
        if event.is_directory:
            return
        
        # Process the new file
        source_path = Path(event.src_path)
        
        # Wait a moment to ensure file write is complete
        import time
        time.sleep(0.5)
        
        try:
            self.watcher.logger.info(f'Detected new file: {source_path.name}')
            self.watcher.create_action_file(source_path)
        except Exception as e:
            self.watcher.logger.error(f'Error processing file {source_path.name}: {e}')


class FileSystemWatcher(BaseWatcher):
    """Monitors Inbox folder for new file drops"""
    
    def __init__(self, vault_path: str, inbox_path: str = None):
        """
        Initialize File System Watcher
        
        Args:
            vault_path: Path to Obsidian vault
            inbox_path: Path to Inbox folder (default: vault_path/Inbox)
        """
        super().__init__(vault_path, check_interval=30)
        
        self.inbox_path = Path(inbox_path) if inbox_path else self.vault_path / 'Inbox'
        self.inbox_path.mkdir(parents=True, exist_ok=True)
        
        # Setup watchdog observer
        self.observer = Observer()
        self.event_handler = InboxFileHandler(self)
    
    def check_for_updates(self) -> List[Path]:
        """
        Check Inbox folder for existing files (used on startup)
        
        Returns:
            List of existing files in Inbox
        """
        try:
            # Get all files in Inbox (excluding hidden files)
            files = [
                f for f in self.inbox_path.iterdir()
                if f.is_file() and not f.name.startswith('.')
            ]
            return files
        except Exception as e:
            self.logger.error(f'Error checking inbox: {e}')
            return []
    
    def create_action_file(self, file_path: Path) -> Path:
        """
        Create action file for dropped file
        
        Args:
            file_path: Path to the dropped file
            
        Returns:
            Path to created action file
        """
        try:
            # Get file metadata
            stats = file_path.stat()
            file_size = stats.st_size
            file_ext = file_path.suffix.lower()
            file_type = self._get_file_type(file_ext)
            
            # Create markdown content
            content = f"""---
type: file_drop
original_name: {file_path.name}
file_type: {file_type}
extension: {file_ext}
size_bytes: {file_size}
size_human: {self._human_readable_size(file_size)}
detected: {datetime.now().isoformat()}
status: pending
---

## File Information

**Filename:** {file_path.name}  
**Type:** {file_type}  
**Size:** {self._human_readable_size(file_size)}  
**Location:** `{file_path}`

---

## Suggested Actions

- [ ] Review file contents
- [ ] Extract text/data if applicable
- [ ] Categorize and organize
- [ ] Process according to file type
- [ ] Move to Done when complete

## Processing Notes

*AI Employee detected this file drop. Determine appropriate action based on file type and content.*

### File Type Specific Actions

"""
            
            # Add type-specific suggestions
            if file_type == 'Document':
                content += "- [ ] Extract text for analysis\n- [ ] Check for action items or deadlines\n"
            elif file_type == 'Image':
                content += "- [ ] Run OCR if contains text\n- [ ] Check for receipts or invoices\n"
            elif file_type == 'Spreadsheet':
                content += "- [ ] Import data to accounting system\n- [ ] Analyze for financial insights\n"
            elif file_type == 'PDF':
                content += "- [ ] Extract text and tables\n- [ ] Check for invoices or contracts\n"
            
            # Create unique filename for action file
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            action_filename = f'FILE_{timestamp}_{file_path.stem}.md'
            action_filepath = self.needs_action / action_filename
            
            # Write action file
            action_filepath.write_text(content, encoding='utf-8')
            
            self.logger.info(f'Created action file: {action_filename}')
            return action_filepath
            
        except Exception as e:
            self.logger.error(f'Error creating action file for {file_path.name}: {e}')
            raise
    
    def _get_file_type(self, extension: str) -> str:
        """Determine file type from extension"""
        ext_map = {
            '.pdf': 'PDF',
            '.doc': 'Document',
            '.docx': 'Document',
            '.txt': 'Text',
            '.md': 'Markdown',
            '.xls': 'Spreadsheet',
            '.xlsx': 'Spreadsheet',
            '.csv': 'CSV',
            '.jpg': 'Image',
            '.jpeg': 'Image',
            '.png': 'Image',
            '.gif': 'Image',
            '.mp4': 'Video',
            '.mov': 'Video',
            '.zip': 'Archive',
            '.rar': 'Archive',
        }
        return ext_map.get(extension.lower(), 'Unknown')
    
    def _human_readable_size(self, size_bytes: int) -> str:
        """Convert bytes to human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"
    
    def run(self):
        """
        Main run loop - start watchdog observer
        """
        self.logger.info(f'Starting {self.__class__.__name__}')
        self.logger.info(f'Monitoring folder: {self.inbox_path}')
        
        # Process existing files on startup
        existing_files = self.check_for_updates()
        if existing_files:
            self.logger.info(f'Found {len(existing_files)} existing file(s) in Inbox')
            for file_path in existing_files:
                try:
                    self.create_action_file(file_path)
                    self.update_dashboard(f"Processed existing file: {file_path.name}")
                except Exception as e:
                    self.logger.error(f'Error processing existing file: {e}')
        
        # Start continuous monitoring
        self.observer.schedule(self.event_handler, str(self.inbox_path), recursive=False)
        self.observer.start()
        
        self.logger.info('File watcher active. Press Ctrl+C to stop.')
        
        try:
            while True:
                import time
                time.sleep(1)
        except KeyboardInterrupt:
            self.logger.info('Shutting down file watcher...')
            self.observer.stop()
        
        self.observer.join()


def main():
    """Main entry point for File System Watcher"""
    # Get configuration from environment
    vault_path = os.getenv('VAULT_PATH', r'e:\hackton 0\New folder\AI_Employee_Vault')
    inbox_path = os.getenv('INBOX_FOLDER', r'e:\hackton 0\New folder\AI_Employee_Vault\Inbox')
    
    print("=" * 60)
    print("📁 File System Watcher - AI Employee")
    print("=" * 60)
    print(f"Vault: {vault_path}")
    print(f"Inbox: {inbox_path}")
    print(f"Monitoring for file drops...")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    
    # Create and run watcher
    watcher = FileSystemWatcher(vault_path, inbox_path)
    watcher.run()


if __name__ == '__main__':
    main()
