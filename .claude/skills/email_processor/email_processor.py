"""
Email Processor Skill - Executable Implementation
Processes email items from /Needs_Action
Called by main processor
"""

from datetime import datetime
from pathlib import Path


class EmailProcessor:
    """Email processing skill following Company_Handbook rules"""
    
    def __init__(self, vault_path: Path):
        """
        Initialize email processor skill
        
        Args:
            vault_path: Path to Obsidian vault
        """
        self.vault_path = vault_path
        self.handbook = vault_path / 'Company_Handbook.md'
        
    def process(self, content: str, metadata: dict) -> dict:
        """
        Process an email item using AI reasoning
        
        Args:
            content: Raw email content (may be None or empty)
            metadata: Extracted metadata (may be incomplete)
            
        Returns:
            Processing result with category, priority, actions
        """
        # EDGE CASE: Handle None or empty content
        if content is None:
            content = ""
        
        # EDGE CASE: Handle None metadata
        if metadata is None:
            metadata = {}
        
        # EDGE CASE: Safely extract metadata with defaults
        sender = metadata.get('from', 'unknown@unknown.com')
        subject = metadata.get('subject', 'No Subject')
        
        # EDGE CASE: Validate content before processing
        content_str = str(content).strip()
        
        # AI Categorization Logic with fallbacks
        try:
            category = self._categorize_email(content_str)
        except Exception as e:
            # FALLBACK: If categorization fails, default to General
            category = 'General'
        
        try:
            priority = self._prioritize_email(content_str, category)
        except Exception as e:
            # FALLBACK: If prioritization fails, default to Medium
            priority = 'Medium'
        
        try:
            suggested_actions = self._suggest_actions(category, priority, content_str)
        except Exception as e:
            # FALLBACK: Provide default action
            suggested_actions = ['Review manually', 'Categorize and archive']
        
        # Check if approval needed (per Company_Handbook)
        needs_approval = self._check_approval_required(category, priority)
        
        return {
            'type': 'email',
            'sender': sender,
            'subject': subject,
            'category': category,
            'priority': priority,
            'suggested_actions': suggested_actions,
            'needs_approval': needs_approval,
            'action': 'Email triaged and categorized',
            'timestamp': datetime.now().isoformat()
        }
    
    def _categorize_email(self, content: str) -> str:
        """
        Categorize email based on content analysis
        
        Categories: Financial, Calendar, Support, General
        
        EDGE CASES HANDLED:
        - Empty content → General
        - None content → General
        - Non-string content → Convert to string
        """
        # EDGE CASE: Handle empty or None content
        if not content:
            return 'General'
        
        # EDGE CASE: Ensure content is string
        try:
            content_lower = str(content).lower()
        except:
            return 'General'
        
        # Financial keywords
        if any(word in content_lower for word in [
            'invoice', 'payment', 'bill', 'receipt', 'transaction',
            'account', 'balance', 'charge', 'refund', 'subscription',
            '$', 'usd', 'amount', 'pay', 'wire', 'transfer'
        ]):
            return 'Financial'
        
        # Calendar keywords
        elif any(word in content_lower for word in [
            'meeting', 'call', 'schedule', 'appointment', 'calendar',
            'conference', 'zoom', 'teams', 'meet'
        ]):
            return 'Calendar'
        
        # Support keywords
        elif any(word in content_lower for word in [
            'help', 'support', 'question', 'issue', 'problem',
            'error', 'bug', 'request', 'assist'
        ]):
            return 'Support'
        
        # Default
        return 'General'
    
    def _prioritize_email(self, content: str, category: str) -> str:
        """
        Assign priority level
        
        Levels: High, Medium, Low
        
        EDGE CASES HANDLED:
        - Empty content → Default Medium
        - None category → Default Medium
        - Malformed amounts → Ignore, use keyword priority
        - No matches → Default Medium (safe fallback)
        """
        # EDGE CASE: Handle empty content or None
        if not content:
            return 'Medium'
        
        try:
            content_lower = str(content).lower()
        except:
            return 'Medium'
        
        # High priority keywords (STRICT ENFORCEMENT)
        if any(word in content_lower for word in [
            'urgent', 'asap', 'immediately', 'critical', 'emergency',
            'important', 'deadline', 'overdue', 'action required'
        ]):
            return 'High'
        
        # Financial over threshold is HIGH (SAFETY CRITICAL)
        if category == 'Financial':
            # Look for dollar amounts with robust regex
            import re
            try:
                # Match various formats: $500, $5,000, $5000.00
                amounts = re.findall(r'\$([0-9,]+(?:\.[0-9]+)?)', content)
                if amounts:
                    max_amount = max([float(a.replace(',', '')) for a in amounts])
                    if max_amount > 100:  # ANY financial over $100 is HIGH
                        return 'High'
            except Exception:
                # EDGE CASE: If amount parsing fails on Financial, default to Medium (safer than Low)
                return 'Medium'
        
        # Calendar items are typically medium
        if category == 'Calendar':
            return 'Medium'
        
        # Newsletter/updates are low
        if any(word in content_lower for word in [
            'newsletter', 'unsubscribe', 'digest', 'weekly',
            'update', 'notification'
        ]):
            return 'Low'
        
        # Default medium (SAFE FALLBACK)
        return 'Medium'
    
    def _suggest_actions(self, category: str, priority: str, content: str) -> list:
        """
        Suggest appropriate actions based on email type
        
        Returns:
            List of suggested actions
        """
        actions = []
        
        if category == 'Financial':
            if priority == 'High':
                actions.append('Review invoice/payment details')
                actions.append('Verify amount and vendor')
                actions.append('Route to approval if over threshold')
            else:
                actions.append('Log financial record')
                actions.append('File for monthly review')
        
        elif category == 'Calendar':
            actions.append('Check calendar availability')
            actions.append('Confirm or propose alternative time')
            actions.append('Add to calendar if accepted')
        
        elif category == 'Support':
            if priority == 'High':
                actions.append('Respond within 2 hours')
                actions.append('Escalate if technical issue')
            else:
                actions.append('Respond within 24 hours')
                actions.append('Provide solution or next steps')
        
        else:  # General
            actions.append('Read and categorize')
            actions.append('Respond if action required')
            actions.append('Archive')
        
        return actions
    
    def _check_approval_required(self, category: str, priority: str) -> bool:
        """
        Determine if human approval is required
        
        Based on Company_Handbook rules
        """
        # High priority financial always needs approval
        if category == 'Financial' and priority == 'High':
            return True
        
        # High priority in general needs review
        if priority == 'High':
            return True
        
        return False
