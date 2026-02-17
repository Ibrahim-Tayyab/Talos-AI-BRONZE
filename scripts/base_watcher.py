"""
Base Watcher Template - Abstract class for all monitoring scripts
All watchers inherit from this class for consistent behavior
"""

import time
import logging
from pathlib import Path
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Any
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class BaseWatcher(ABC):
    """Abstract base class for all watcher scripts"""
    
    def __init__(self, vault_path: str, check_interval: int = 60):
        """
        Initialize the base watcher
        
        Args:
            vault_path: Path to Obsidian vault root
            check_interval: Seconds between checks
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.check_interval = check_interval
        
        # Setup logging
        self.logger = logging.getLogger(self.__class__.__name__)
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.vault_path / 'Logs' / f'{self.__class__.__name__}.log'),
                logging.StreamHandler()
            ]
        )
        
        # Ensure directories exist
        self.needs_action.mkdir(parents=True, exist_ok=True)
        (self.vault_path / 'Logs').mkdir(parents=True, exist_ok=True)
    
    @abstractmethod
    def check_for_updates(self) -> List[Any]:
        """
        Check for new items to process
        Must be implemented by child classes
        
        Returns:
            List of new items to process
        """
        pass
    
    @abstractmethod
    def create_action_file(self, item: Any) -> Path:
        """
        Create .md file in Needs_Action folder
        Must be implemented by child classes
        
        Args:
            item: The item to create an action file for
            
        Returns:
            Path to created file
        """
        pass
    
    def update_dashboard(self, message: str):
        """
        Update the Dashboard.md with recent activity
        
        Args:
            message: Activity message to add
        """
        try:
            dashboard = self.vault_path / 'Dashboard.md'
            if dashboard.exists():
                content = dashboard.read_text(encoding='utf-8')
                
                # Find the Recent Items section
                timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
                activity_line = f"- [{timestamp}] {message}\n"
                
                # Insert after "### Needs Action"
                if "### Needs Action" in content:
                    parts = content.split("### Needs Action")
                    parts[1] = f"\n{activity_line}" + parts[1]
                    content = "### Needs Action".join(parts)
                    dashboard.write_text(content, encoding='utf-8')
                    self.logger.info(f"Updated dashboard: {message}")
        except Exception as e:
            self.logger.error(f"Failed to update dashboard: {e}")
    
    def run(self):
        """
        Main run loop - continuously check for updates
        """
        self.logger.info(f'Starting {self.__class__.__name__}')
        self.logger.info(f'Monitoring every {self.check_interval} seconds')
        self.logger.info(f'Writing to: {self.needs_action}')
        
        while True:
            try:
                items = self.check_for_updates()
                
                if items:
                    self.logger.info(f'Found {len(items)} new item(s)')
                    
                for item in items:
                    try:
                        filepath = self.create_action_file(item)
                        self.logger.info(f'Created action file: {filepath.name}')
                        self.update_dashboard(f"New {self.__class__.__name__} item: {filepath.name}")
                    except Exception as e:
                        self.logger.error(f'Error processing item: {e}')
                        
            except KeyboardInterrupt:
                self.logger.info('Shutting down gracefully...')
                break
            except Exception as e:
                self.logger.error(f'Error in main loop: {e}')
            
            time.sleep(self.check_interval)


if __name__ == '__main__':
    print("This is a base class template. Create specific watchers by inheriting from BaseWatcher.")
    print("See gmail_watcher.py or filesystem_watcher.py for examples.")
