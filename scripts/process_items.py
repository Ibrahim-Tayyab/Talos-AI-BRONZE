"""
Process Items - Core AI reasoning script (REFACTORED)
Orchestrates Agent Skills - NO hardcoded AI logic
Works with both Claude Code and Gemini (FREE)
"""

import os
import sys
from pathlib import Path
from datetime import datetime
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add parent directory and skills to path
sys.path.append(str(Path(__file__).parent))
sys.path.append(str(Path(__file__).parent.parent / '.claude' / 'skills'))

# Import Agent Skills
from email_processor.email_processor import EmailProcessor
from task_manager.task_manager import TaskManager


class ItemProcessor:
    """
    Orchestrates Agent Skills to process items from Needs_Action folder
    NO hardcoded AI logic - delegates to Skills
    """
    
    def __init__(self, vault_path: str):
        """
        Initialize processor with Agent Skills
        
        Args:
            vault_path: Path to Obsidian vault
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.done = self.vault_path / 'Done'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.dashboard = self.vault_path / 'Dashboard.md'
        
        # Initialize Agent Skills
        self.email_processor = EmailProcessor(self.vault_path)
        self.task_manager = TaskManager(self.vault_path)
        
        # Setup logging
        self.logger = logging.getLogger('ItemProcessor')
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.vault_path / 'Logs' / 'processor.log'),
                logging.StreamHandler()
            ]
        )
        
        # Ensure directories exist
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self.done.mkdir(parents=True, exist_ok=True)
        self.pending_approval.mkdir(parents=True, exist_ok=True)
        (self.vault_path / 'Logs').mkdir(parents=True, exist_ok=True)
        
        self.logger.info('ItemProcessor initialized with Agent Skills')
    
    def get_pending_items(self):
        """Get all items in Needs_Action folder"""
        try:
            items = list(self.needs_action.glob('*.md'))
            return items
        except Exception as e:
            self.logger.error(f'Error getting pending items: {e}')
            return []
    
    def process_item(self, item_path: Path):
        """
        Process a single item by calling appropriate Agent Skill
        
        Args:
            item_path: Path to the item file
        """
        try:
            self.logger.info(f'Processing: {item_path.name}')
            
            # Read item content
            content = item_path.read_text(encoding='utf-8')
            
            # Extract metadata
            metadata = self._extract_all_metadata(content)
            item_type = metadata.get('type', 'unknown')
            
            # ========================================
            # DELEGATE TO AGENT SKILLS (NO HARDCODED LOGIC)
            # ========================================
            
            if item_type == 'email':
                # Call Email Processor Skill
                self.logger.info('Delegating to Email Processor Skill')
                result = self.email_processor.process(content, metadata)
            else:
                # Call Task Manager Skill (handles file_drop and generic)
                self.logger.info('Delegating to Task Manager Skill')
                result = self.task_manager.process(content, metadata)
            
            # ========================================
            # POST-PROCESSING (WORKFLOW ONLY)
            # ========================================
            
            # Create completion record
            self._create_completion_record(item_path, result)
            
            # Check if approval needed
            if result.get('needs_approval', False):
                # Move to Pending_Approval
                pending_path = self.pending_approval / item_path.name
                item_path.rename(pending_path)
                self.logger.info(f'Moved to Pending_Approval: {item_path.name}')
                self._update_dashboard(f"Needs Approval: {item_path.name}")
            else:
                # Move to Done
                done_path = self.done / item_path.name
                item_path.rename(done_path)
                self.logger.info(f'Completed: {item_path.name}')
                self._update_dashboard(f"Processed: {item_path.name}")
            
            return True
            
        except Exception as e:
            self.logger.error(f'Error processing {item_path.name}: {e}')
            return False
    
    def _extract_all_metadata(self, content: str) -> dict:
        """
        Extract all metadata from frontmatter
        
        Returns:
            Dictionary of metadata
        """
        metadata = {}
        try:
            lines = content.split('\n')
            in_frontmatter = False
            
            for line in lines:
                if line.strip() == '---':
                    in_frontmatter = not in_frontmatter
                    continue
                
                if in_frontmatter and ':' in line:
                    k, v = line.split(':', 1)
                    metadata[k.strip()] = v.strip()
            
        except Exception as e:
            self.logger.error(f'Error extracting metadata: {e}')
        
        return metadata
    
    def _create_completion_record(self, item_path: Path, result: dict):
        """
        Create a completion record in the Done folder
        
        Args:
            item_path: Original item path
            result: Processing result from Agent Skill
        """
        try:
            record_path = self.done / f'COMPLETED_{item_path.stem}.md'
            
            record_content = f"""---
original_file: {item_path.name}
processed_at: {result['timestamp']}
processor: Agent Skills v1.0
skill_used: {result['type']}
---

# Processing Record

**Original Item:** {item_path.name}  
**Processed:** {result['timestamp']}  
**Type:** {result['type']}  
**Action Taken:** {result['action']}

## Details

"""
            # Add type-specific details
            for key, value in result.items():
                if key not in ['type', 'action', 'timestamp']:
                    if isinstance(value, list):
                        record_content += f"- **{key.title()}:**\n"
                        for item in value:
                            record_content += f"  - {item}\n"
                    else:
                        record_content += f"- **{key.title()}:** {value}\n"
            
            record_content += "\n---\n\n*Automatically processed by AI Employee using Agent Skills*\n"
            
            record_path.write_text(record_content, encoding='utf-8')
            
        except Exception as e:
            self.logger.error(f'Error creating completion record: {e}')
    
    def _update_dashboard(self, message: str):
        """Update Dashboard with activity"""
        try:
            if not self.dashboard.exists():
                return
            
            content = self.dashboard.read_text(encoding='utf-8')
            timestamp = datetime.now().strftime('%Y-%m-%d %I:%M %p')
            
            # Add to recent activity
            activity_line = f"- [{timestamp}] {message}\n"
            
            # Insert after "### Recently Completed"
            if "### Recently Completed" in content:
                parts = content.split("### Recently Completed")
                lines = parts[1].split('\n')
                lines.insert(1, activity_line.rstrip())
                parts[1] = '\n'.join(lines)
                content = "### Recently Completed".join(parts)
                
                self.dashboard.write_text(content, encoding='utf-8')
                self.logger.info(f'Dashboard updated: {message}')
                
        except Exception as e:
            self.logger.error(f'Error updating dashboard: {e}')
    
    def process_all(self):
        """Process all pending items using Agent Skills"""
        items = self.get_pending_items()
        
        if not items:
            self.logger.info('No items to process')
            return 0
        
        self.logger.info(f'Found {len(items)} item(s) to process')
        
        processed = 0
        for item in items:
            if self.process_item(item):
                processed += 1
        
        self.logger.info(f'Successfully processed {processed}/{len(items)} items using Agent Skills')
        return processed


def main():
    """Main entry point"""
    vault_path = os.getenv('VAULT_PATH', r'e:\hackton 0\New folder\AI_Employee_Vault')
    
    print("=" * 60)
    print("AI Employee - Agent Skills Processor")
    print("=" * 60)
    print(f"Vault: {vault_path}")
    print("Processing items using Agent Skills...")
    print("  - Email Processor Skill: Email triage & categorization")
    print("  - Task Manager Skill: File handling & workflow")
    print("=" * 60)
    
    processor = ItemProcessor(vault_path)
    processed = processor.process_all()
    
    print("=" * 60)
    print(f"Processed {processed} item(s) via Agent Skills")
    print("=" * 60)


if __name__ == '__main__':
    main()
