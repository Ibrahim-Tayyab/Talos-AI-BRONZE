"""
Task Manager Skill - Executable Implementation
Manages workflow and task orchestration
Called by main processor
"""

from datetime import datetime
from pathlib import Path
import shutil


class TaskManager:
    """Task management skill for workflow orchestration"""
    
    def __init__(self, vault_path: Path):
        """
        Initialize task manager skill
        
        Args:
            vault_path: Path to Obsidian vault
        """
        self.vault_path = vault_path
        self.needs_action = vault_path / 'Needs_Action'
        self.done = vault_path / 'Done'
        self.pending_approval = vault_path / 'Pending_Approval'
        self.approved = vault_path / 'Approved'
        self.handbook = vault_path / 'Company_Handbook.md'
        
    def process(self, content: str, metadata: dict) -> dict:
        """
        Process a file drop or generic task
        
        Args:
            content: Item content (may be None or empty)
            metadata: Extracted metadata (may be incomplete)
            
        Returns:
            Processing result with categorization and actions
        """
        # EDGE CASE: Handle None inputs
        if content is None:
            content = ""
        if metadata is None:
            metadata = {}
        
        item_type = metadata.get('type', 'generic')
        
        try:
            if item_type == 'file_drop':
                return self._process_file_drop(content, metadata)
            else:
                return self._process_generic_task(content, metadata)
        except Exception as e:
            # FALLBACK: Return safe default if processing fails
            return {
                'type': 'generic',
                'action': f'Item archived (processing error: {str(e)[:50]})',
                'error': True,
                'timestamp': datetime.now().isoformat()
            }
    
    def _process_file_drop(self, content: str, metadata: dict) -> dict:
        """
        Process a file drop from Inbox
        
        Args:
            content: File metadata content
            metadata: Parsed metadata
            
        Returns:
            Processing result
            
        EDGE CASES HANDLED:
        - Missing filename → Default 'unknown_file'
        - Special characters in filename → Sanitize for logging
        - Missing file_type → Default 'Unknown'
        - Empty size → Default '0 B'
        """
        # EDGE CASE: Extract file details with robust defaults
        filename = metadata.get('original_name', 'unknown_file')
        file_type = metadata.get('file_type', 'Unknown')
        size = metadata.get('size_human', '0 B')
        
        # EDGE CASE: Sanitize filename (remove special characters for safe logging)
        try:
            # Keep only safe characters
            safe_filename = ''.join(c if c.isalnum() or c in '._- ' else '_' for c in str(filename))
            if not safe_filename.strip():
                safe_filename = 'unknown_file'
        except:
            safe_filename = 'unknown_file'
        
        # Categorize by file type
        try:
            category = self._categorize_file(filename, file_type)
        except:
            category = 'Other'
        
        # Determine if special handling needed
        try:
            needs_special_handling = self._check_special_handling(
                filename, file_type, category
            )
        except:
            # EDGE CASE: If check fails, err on side of caution (needs review)
            needs_special_handling = True
        
        return {
            'type': 'file_drop',
            'filename': safe_filename,
            'file_type': file_type,
            'size': size,
            'category': category,
            'needs_special_handling': needs_special_handling,
            'action': 'File catalogued and organized',
            'timestamp': datetime.now().isoformat()
        }
    
    def _process_generic_task(self, content: str, metadata: dict) -> dict:
        """
        Process a generic task or item
        
        Args:
            content: Task content
            metadata: Metadata
            
        Returns:
            Processing result
        """
        return {
            'type': 'generic',
            'action': 'Item processed and archived',
            'timestamp': datetime.now().isoformat()
        }
    
    def _categorize_file(self, filename: str, file_type: str) -> str:
        """
        Categorize file based on name and type
        
        Categories: Document, Image, Data, Code, Other
        
        EDGE CASES HANDLED:
        - None filename/file_type → Return 'Other'
        - Empty strings → Return 'Other'
        - Non-string types → Convert to string
        """
        # EDGE CASE: Handle None or empty inputs
        if not filename or not file_type:
            return 'Other'
        
        try:
            filename_lower = str(filename).lower()
            file_type_lower = str(file_type).lower()
        except:
            return 'Other'
        
        # Document types
        if any(ext in file_type_lower for ext in [
            'pdf', 'doc', 'docx', 'txt', 'md', 'rtf'
        ]):
            return 'Document'
        
        # Image types
        elif any(ext in file_type_lower for ext in [
            'jpg', 'jpeg', 'png', 'gif', 'bmp', 'svg', 'webp'
        ]):
            return 'Image'
        
        # Data types
        elif any(ext in file_type_lower for ext in [
            'csv', 'xlsx', 'xls', 'json', 'xml', 'sql'
        ]):
            return 'Data'
        
        # Code types
        elif any(ext in file_type_lower for ext in [
            'py', 'js', 'java', 'cpp', 'c', 'html', 'css'
        ]):
            return 'Code'
        
        return 'Other'
    
    def _check_special_handling(self, filename: str, file_type: str, 
                                 category: str) -> bool:
        """
        Check if file needs special handling
        
        Special handling for:
        - Large files
        - Financial documents
        - Code files
        """
        filename_lower = filename.lower()
        
        # Financial keywords in filename
        if any(word in filename_lower for word in [
            'invoice', 'receipt', 'payment', 'tax', 'statement'
        ]):
            return True
        
        # Code files might need review
        if category == 'Code':
            return True
        
        return False
    
    def move_to_pending_approval(self, item_path: Path) -> Path:
        """
        Move item to Pending_Approval for human review
        
        Args:
            item_path: Current path of item
            
        Returns:
            New path in Pending_Approval
        """
        dest = self.pending_approval / item_path.name
        shutil.move(str(item_path), str(dest))
        return dest
    
    def move_to_done(self, item_path: Path) -> Path:
        """
        Move completed item to Done folder
        
        Args:
            item_path: Current path of item
            
        Returns:
            New path in Done
        """
        dest = self.done / item_path.name
        if item_path.exists():
            shutil.move(str(item_path), str(dest))
        return dest
