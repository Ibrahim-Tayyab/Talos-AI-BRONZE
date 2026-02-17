"""
Orchestrator - Master coordination script for AI Employee
Handles scheduling, folder watching, and Claude Code triggering
"""

import os
import time
import logging
from pathlib import Path
from datetime import datetime
from typing import List
from dotenv import load_dotenv

# Load environment
load_dotenv()


class Orchestrator:
    """Master orchestrator for AI Employee system"""
    
    def __init__(self, vault_path: str):
        """
        Initialize orchestrator
        
        Args:
            vault_path: Path to Obsidian vault
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.dashboard = self.vault_path / 'Dashboard.md'
        
        # Setup logging
        self.logger = logging.getLogger('Orchestrator')
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.vault_path / 'Logs' / 'orchestrator.log'),
                logging.StreamHandler()
            ]
        )
        
        self.logger.info('Orchestrator initialized')
    
    def count_pending_items(self) -> int:
        """Count items in Needs_Action folder"""
        try:
            items = list(self.needs_action.glob('*.md'))
            return len(items)
        except Exception as e:
            self.logger.error(f'Error counting items: {e}')
            return 0
    
    def update_system_status(self):
        """Update system status in Dashboard"""
        try:
            if not self.dashboard.exists():
                return
            
            pending_count = self.count_pending_items()
            timestamp = datetime.now().strftime('%Y-%m-%d %I:%M %p')
            
            content = self.dashboard.read_text(encoding='utf-8')
            
            # Update "Pending Actions" count
            content = content.replace(
                '**Pending Actions:** 0',
                f'**Pending Actions:** {pending_count}'
            )
            
            # Update Last Updated timestamp
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if line.startswith('**Last Updated:**'):
                    lines[i] = f'**Last Updated:** {timestamp}'
                    break
            
            content = '\n'.join(lines)
            self.dashboard.write_text(content, encoding='utf-8')
            
            self.logger.info(f'Updated dashboard: {pending_count} pending items')
            
        except Exception as e:
            self.logger.error(f'Error updating dashboard: {e}')
    
    def trigger_claude_processing(self):
        """
        Trigger Claude Code to process pending items
        (Bronze Tier: Manual trigger only, automated in Silver+)
        """
        pending = self.count_pending_items()
        
        if pending > 0:
            self.logger.info(f'{pending} items pending - ready for Claude processing')
            self.logger.info('Run: claude code --prompt "Process all files in /Needs_Action"')
        else:
            self.logger.debug('No pending items')
    
    def run(self):
        """Main orchestration loop"""
        self.logger.info('=' * 60)
        self.logger.info('Orchestrator - AI Employee')
        self.logger.info('=' * 60)
        self.logger.info(f'Vault: {self.vault_path}')
        self.logger.info('Monitoring system status...')
        self.logger.info('Press Ctrl+C to stop')
        self.logger.info('=' * 60)
        
        check_interval = 60  # Check every minute
        
        try:
            while True:
                # Update dashboard
                self.update_system_status()
                
                # Check for pending items
                self.trigger_claude_processing()
                
                # Wait before next check
                time.sleep(check_interval)
                
        except KeyboardInterrupt:
            self.logger.info('Shutting down orchestrator...')


def main():
    """Main entry point"""
    vault_path = os.getenv('VAULT_PATH', r'e:\hackton 0\New folder\AI_Employee_Vault')
    
    orchestrator = Orchestrator(vault_path)
    orchestrator.run()


if __name__ == '__main__':
    main()
