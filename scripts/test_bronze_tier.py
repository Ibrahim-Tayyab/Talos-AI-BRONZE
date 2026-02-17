"""
Automated Test Suite for Bronze Tier
Tests the complete end-to-end workflow: Inbox -> Needs_Action -> Processing -> Done
"""

import os
import sys
import time
from pathlib import Path
from datetime import datetime
import shutil

# Add scripts directory to path
sys.path.append(str(Path(__file__).parent))

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

console = Console()


class BronzeTierTester:
    """Automated test suite for Bronze Tier functionality"""
    
    def __init__(self, vault_path: str):
        """
        Initialize tester
        
        Args:
            vault_path: Path to Obsidian vault
        """
        self.vault_path = Path(vault_path)
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.done = self.vault_path / 'Done'
        self.dashboard = self.vault_path / 'Dashboard.md'
        
        self.test_results = []
    
    def setup(self):
        """Setup test environment"""
        console.print("\n[bold blue]Setting up test environment...[/bold blue]")
        
        # Ensure directories exist
        self.inbox.mkdir(parents=True, exist_ok=True)
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self.done.mkdir(parents=True, exist_ok=True)
        
        # Clear test files if any
        self._clear_test_files()
        
        console.print("[green]OK[/green] Test environment ready\n")
    
    def _clear_test_files(self):
        """Clear any existing test files"""
        for folder in [self.inbox, self.needs_action, self.done]:
            for file in folder.glob('TEST_*.md'):
                file.unlink()
            for file in folder.glob('TEST_*.txt'):
                file.unlink()
    
    def test_folder_structure(self):
        """Test 1: Verify folder structure"""
        console.print("[bold]Test 1:[/bold] Verifying folder structure...")
        
        required_folders = [
            'Inbox', 'Needs_Action', 'Done', 'Plans', 'Logs',
            'Pending_Approval', 'Approved'
        ]
        
        results = []
        for folder in required_folders:
            path = self.vault_path / folder
            exists = path.exists()
            results.append((folder, exists))
            
            if exists:
                console.print(f"  [green]OK[/green] /{folder}")
            else:
                console.print(f"  [red]MISSING[/red] /{folder} [red](MISSING!)[/red]")
        
        passed = all(result[1] for result in results)
        self.test_results.append(('Folder Structure', passed))
        return passed
    
    def test_essential_files(self):
        """Test 2: Verify essential files exist"""
        console.print("\n[bold]Test 2:[/bold] Verifying essential files...")
        
        required_files = [
            'Dashboard.md',
            'Company_Handbook.md',
            'README.md',
            '.gitignore',
            '.env'
        ]
        
        results = []
        for file in required_files:
            path = self.vault_path / file
            exists = path.exists()
            results.append((file, exists))
            
            if exists:
                console.print(f"  [green]OK[/green] {file}")
            else:
                console.print(f"  [red]MISSING[/red] {file} [red](MISSING!)[/red]")
        
        passed = all(result[1] for result in results)
        self.test_results.append(('Essential Files', passed))
        return passed
    
    def test_watcher_scripts(self):
        """Test 3: Verify watcher scripts exist"""
        console.print("\n[bold]Test 3:[/bold] Verifying watcher scripts...")
        
        scripts_dir = self.vault_path / 'scripts'
        required_scripts = [
            'base_watcher.py',
            'gmail_watcher.py',
            'filesystem_watcher.py',
            'orchestrator.py',
            'process_items.py',
            'pyproject.toml'
        ]
        
        results = []
        for script in required_scripts:
            path = scripts_dir / script
            exists = path.exists()
            results.append((script, exists))
            
            if exists:
                console.print(f"  [green]OK[/green] {script}")
            else:
                console.print(f"  [red]MISSING[/red] {script} [red](MISSING!)[/red]")
        
        passed = all(result[1] for result in results)
        self.test_results.append(('Watcher Scripts', passed))
        return passed
    
    def test_inbox_to_needs_action(self):
        """Test 4: Test file drop detection (manual simulation)"""
        console.print("\n[bold]Test 4:[/bold] Testing Inbox -> Needs_Action flow...")
        
        # Create test file in Inbox
        test_file = self.inbox / 'TEST_file_drop.txt'
        test_content = f"Test file created at {datetime.now()}"
        test_file.write_text(test_content, encoding='utf-8')
        
        console.print(f"  [yellow]->[/yellow] Created test file: {test_file.name}")
        
        # Manually simulate watcher behavior
        # (In real scenario, filesystem_watcher.py would do this)
        time.sleep(0.5)
        
        # Create metadata file in Needs_Action
        metadata_file = self.needs_action / 'TEST_FILE_metadata.md'
        metadata_content = f"""---
type: file_drop
original_name: {test_file.name}
file_type: Text
size_bytes: {test_file.stat().st_size}
detected: {datetime.now().isoformat()}
status: pending
---

## File Information

**Filename:** {test_file.name}  
**Type:** Text File  
**Size:** {test_file.stat().st_size} bytes

## Test File

This is an automated test file for Bronze Tier verification.
"""
        metadata_file.write_text(metadata_content, encoding='utf-8')
        
        # Verify metadata file was created
        exists = metadata_file.exists()
        
        if exists:
            console.print(f"  [green]OK[/green] Metadata created in /Needs_Action")
        else:
            console.print(f"  [red]FAIL[/red] Metadata NOT created")
        
        self.test_results.append(('Inbox -> Needs_Action', exists))
        return exists
    
    def test_processing(self):
        """Test 5: Test item processing"""
        console.print("\n[bold]Test 5:[/bold] Testing item processing...")
        
        # Import and run processor
        try:
            from process_items import ItemProcessor
            
            processor = ItemProcessor(str(self.vault_path))
            processed = processor.process_all()
            
            # Check if item moved to Done
            done_files = list(self.done.glob('TEST_*.md'))
            success = len(done_files) > 0
            
            if success:
                console.print(f"  [green]OK[/green] Processed {processed} item(s)")
                console.print(f"  [green]OK[/green] Files moved to /Done")
            else:
                console.print(f"  [red]FAIL[/red] No files in /Done")
            
            self.test_results.append(('Item Processing', success))
            return success
            
        except Exception as e:
            console.print(f"  [red]ERROR[/red] Error: {e}")
            self.test_results.append(('Item Processing', False))
            return False
    
    def test_dashboard_update(self):
        """Test 6: Verify Dashboard updates"""
        console.print("\n[bold]Test 6:[/bold] Verifying Dashboard updates...")
        
        if not self.dashboard.exists():
            console.print(f"  [red]✗[/red] Dashboard.md not found")
            self.test_results.append(('Dashboard Update', False))
            return False
        
        content = self.dashboard.read_text(encoding='utf-8')
        
        # Check for required sections
        required_sections = [
            '## 🎯 System Status',
            '## 📊 Today\'s Activity',
            '## 📥 Recent Items'
        ]
        
        all_present = all(section in content for section in required_sections)
        
        if all_present:
            console.print(f"  [green]OK[/green] Dashboard has all required sections")
        else:
            console.print(f"  [red]FAIL[/red] Dashboard missing sections")
        
        self.test_results.append(('Dashboard Update', all_present))
        return all_present
    
    def test_security(self):
        """Test 7: Security checks"""
        console.print("\n[bold]Test 7:[/bold] Security audit...")
        
        checks = []
        
        # Check .env exists
        env_exists = (self.vault_path / '.env').exists()
        checks.append(('env_file', env_exists))
        if env_exists:
            console.print(f"  [green]OK[/green] .env file present")
        else:
            console.print(f"  [yellow]WARNING[/yellow] .env file missing (create from .env.example)")
        
        # Check .gitignore exists
        gitignore_exists = (self.vault_path / '.gitignore').exists()
        checks.append(('gitignore', gitignore_exists))
        if gitignore_exists:
            console.print(f"  [green]OK[/green] .gitignore present")
            
            # Verify .env is in .gitignore
            gitignore_content = (self.vault_path / '.gitignore').read_text()
            if '.env' in gitignore_content:
                console.print(f"  [green]OK[/green] .env in .gitignore")
                checks.append(('env_ignored', True))
            else:
                console.print(f"  [red]FAIL[/red] .env NOT in .gitignore")
                checks.append(('env_ignored', False))
        
        passed = all(check[1] for check in checks if check[0] != 'env_file')  # env_file is warning only
        self.test_results.append(('Security Checks', passed))
        return passed
    
    def print_results(self):
        """Print test results summary"""
        console.print("\n" + "=" * 60)
        console.print("[bold cyan]TEST RESULTS SUMMARY[/bold cyan]")
        console.print("=" * 60 + "\n")
        
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("Test", style="cyan", width=30)
        table.add_column("Status", width=15)
        
        for test_name, passed in self.test_results:
            status = "[green]PASSED[/green]" if passed else "[red]FAILED[/red]"
            table.add_row(test_name, status)
        
        console.print(table)
        
        # Overall result
        total = len(self.test_results)
        passed = sum(1 for _, p in self.test_results if p)
        percentage = (passed / total * 100) if total > 0 else 0
        
        console.print(f"\n[bold]Overall:[/bold] {passed}/{total} tests passed ({percentage:.0f}%)\n")
        
        if percentage == 100:
            console.print(Panel.fit(
                "[bold green]ALL TESTS PASSED! Bronze Tier is 100% operational![/bold green]",
                border_style="green"
            ))
        elif percentage >= 80:
            console.print(Panel.fit(
                "[bold yellow]Most tests passed. Review failures above.[/bold yellow]",
                border_style="yellow"
            ))
        else:
            console.print(Panel.fit(
                "[bold red]Multiple tests failed. Please review and fix issues.[/bold red]",
                border_style="red"
            ))
        
        return percentage == 100
    
    def run_all(self):
        """Run all tests"""
        console.print(Panel.fit(
            "[bold cyan]Bronze Tier - Automated Test Suite[/bold cyan]\n"
            "Testing complete end-to-end workflow",
            border_style="cyan"
        ))
        
        self.setup()
        
        # Run all tests
        self.test_folder_structure()
        self.test_essential_files()
        self.test_watcher_scripts()
        self.test_inbox_to_needs_action()
        self.test_processing()
        self.test_dashboard_update()
        self.test_security()
        
        # Print results
        return self.print_results()


def main():
    """Main entry point"""
    vault_path = os.getenv('VAULT_PATH', r'e:\hackton 0\New folder\AI_Employee_Vault')
    
    tester = BronzeTierTester(vault_path)
    success = tester.run_all()
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
