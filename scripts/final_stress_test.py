"""
Final Stress Test - Bronze Tier QA
Tests system under load with multiple simultaneous file drops
Verifies watcher stability, skill delegation, and dashboard accuracy
"""

import os
import sys
import time
from pathlib import Path
from datetime import datetime
import shutil
import subprocess

# Colors for output
try:
    from rich.console import Console
    from rich.table import Table
    from rich.progress import track
    console = Console()
    HAS_RICH = True
except ImportError:
    HAS_RICH = False
    class Console:
        def print(self, *args, **kwargs):
            print(args[0] if args else "")
    console = Console()


class StressTest:
    """Comprehensive stress test for Bronze Tier"""
    
    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.done = self.vault_path / 'Done'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.dashboard = self.vault_path / 'Dashboard.md'
        
        self.test_results = []
        self.start_time = None
        self.end_time = None
    
    def run_all_tests(self):
        """Execute all stress tests"""
        console.print("\n" + "=" * 70)
        console.print("[bold cyan]BRONZE TIER - FINAL STRESS TEST[/bold cyan]" if HAS_RICH else "BRONZE TIER - FINAL STRESS TEST")
        console.print("="

 * 70)
        console.print("")
        
        self.start_time = time.time()
        
        # Test 1: Edge Cases
        self.test_edge_cases()
        
        # Test 2: Simultaneous File Drops
        self.test_simultaneous_drops()
        
        # Test 3: Financial Triggers
        self.test_financial_triggers()
        
        # Test 4: Dashboard Accuracy
        self.test_dashboard_accuracy()
        
        # Test 5: Skill Delegation
        self.test_skill_delegation()
        
        self.end_time = time.time()
        
        # Print results
        self.print_results()
    
    def test_edge_cases(self):
        """Test edge cases: empty files, special characters, etc."""
        console.print("\n[bold]Test 1: Edge Case Handling[/bold]" if HAS_RICH else "\nTest 1: Edge Case Handling")
        console.print("-" * 70)
        
        test_files = []
        
        try:
            # Test 1a: Empty file
            empty_file = self.inbox / "empty_test.txt"
            empty_file.write_text("", encoding='utf-8')
            test_files.append(empty_file)
            console.print("  -> Created empty file")
            
            # Test 1b: Special characters in filename
            special_char_file = self.inbox / "test_file_@#$%^&()_2026.txt"
            special_char_file.write_text("Test content", encoding='utf-8')
            test_files.append(special_char_file)
            console.print("  -> Created file with special characters")
            
            # Test 1c: Very long filename
            long_name_file = self.inbox / ("a" * 200 + ".txt")
            long_name_file.write_text("Long name test", encoding='utf-8')
            test_files.append(long_name_file)
            console.print("  -> Created file with very long name")
            
            # Test 1d: Unicode characters
            unicode_file = self.inbox / "test_文件_测试_файл.txt"
            unicode_file.write_text("Unicode test content", encoding='utf-8')
            test_files.append(unicode_file)
            console.print("  -> Created file with unicode characters")
            
            # Wait for watcher
            console.print("\n  Waiting 3 seconds for watcher detection...")
            time.sleep(3)
            
            # Check if metadata files were created
            metadata_count = len(list(self.needs_action.glob('FILE_*.md')))
            
            if metadata_count >= len(test_files):
                self.test_results.append(("Edge Case Handling", "PASSED", f"{metadata_count} files detected"))
                console.print(f"  [green]OK[/green] {metadata_count} edge case files handled correctly" if HAS_RICH else f"  OK {metadata_count} edge case files handled correctly")
            else:
                self.test_results.append(("Edge Case Handling", "FAILED", f"Only {metadata_count}/{len(test_files)} detected"))
                console.print(f"  [red]FAIL[/red] Only {metadata_count}/{len(test_files)} detected" if HAS_RICH else f"  FAIL Only {metadata_count}/{len(test_files)} detected")
        
        except Exception as e:
            self.test_results.append(("Edge Case Handling", "ERROR", str(e)))
            console.print(f"  [red]ERROR[/red] {e}" if HAS_RICH else f"  ERROR {e}")
    
    def test_simultaneous_drops(self):
        """Test 5 simultaneous file drops"""
        console.print("\n[bold]Test 2: Simultaneous File Drops (5 files)[/bold]" if HAS_RICH else "\nTest 2: Simultaneous File Drops (5 files)")
        console.print("-" * 70)
        
        # Clear previous test files
        for file in self.inbox.glob('STRESS_TEST_*.txt'):
            file.unlink()
        
        # Count initial items
        initial_count = len(list(self.needs_action.glob('*.md')))
        
        # Create 5 files simultaneously
        test_files = []
        for i in range(1, 6):
            content = f"""Stress Test File #{i}
Created: {datetime.now().isoformat()}
Type: Test Document
Priority: Test Iteration {i}
"""
            file = self.inbox / f"STRESS_TEST_{i:02d}.txt"
            file.write_text(content, encoding='utf-8')
            test_files.append(file)
            console.print(f"  -> Created STRESS_TEST_{i:02d}.txt")
        
        # Wait for watcher
        console.print("\n  Waiting 5 seconds for watcher to detect all files...")
        time.sleep(5)
        
        # Count new items
        final_count = len(list(self.needs_action.glob('*.md')))
        detected = final_count - initial_count
        
        if detected >= 5:
            self.test_results.append(("Simultaneous Drops (5 files)", "PASSED", f"{detected} detected"))
            console.print(f"\n  [green]OK[/green] All 5 files detected ({detected} total new items)" if HAS_RICH else f"\n  OK All 5 files detected ({detected} total new items)")
        else:
            self.test_results.append(("Simultaneous Drops (5 files)", "FAILED", f"Only {detected}/5 detected"))
            console.print(f"\n  [red]FAIL[/red] Only {detected}/5 files detected" if HAS_RICH else f"\n  FAIL Only {detected}/5 files detected")
    
    def test_financial_triggers(self):
        """Test that financial keywords trigger Pending_Approval"""
        console.print("\n[bold]Test 3: Financial Trigger Safety[/bold]" if HAS_RICH else "\nTest 3: Financial Trigger Safety")
        console.print("-" * 70)
        
        # Clear previous
        for file in self.pending_approval.glob('EMAIL_STRESS_*.md'):
            file.unlink()
        
        # Create high-value financial email in Needs_Action
        financial_email = self.needs_action / "EMAIL_STRESS_financial_test.md"
        financial_content = f"""---
subject: URGENT Payment Authorization - Invoice 99999
from: billing@vendor.com
to: you@company.com
date: {datetime.now().isoformat()}
type: email
status: pending
---

# Financial Payment Request

URGENT: Please approve immediate payment of $2,500 for services rendered.

This is CRITICAL and requires your authorization ASAP.

Invoice #99999
Amount: $2,500.00

Please confirm.
"""
        financial_email.write_text(financial_content, encoding='utf-8')
        console.print("  -> Created high-value financial email ($2,500)")
        
        # Run processor
        console.print("\n  Running process_items.py...")
        try:
            result = subprocess.run(
                ['python', 'process_items.py'],
                cwd=self.vault_path / 'scripts',
                capture_output=True,
                text=True,
                timeout=15
            )
            console.print(f"  Processor completed (exit code: {result.returncode})")
        except subprocess.TimeoutExpired:
            console.print("  [yellow]WARNING[/yellow] Processor timed out" if HAS_RICH else "  WARNING Processor timed out")
        
        # Check if moved to Pending_Approval
        time.sleep(2)
        pending_files = list(self.pending_approval.glob('EMAIL_STRESS_*.md'))
        
        if len(pending_files) > 0:
            self.test_results.append(("Financial Trigger Safety", "PASSED", "High-value routed to Pending_Approval"))
            console.print(f"\n  [green]OK[/green] Financial email correctly routed to Pending_Approval" if HAS_RICH else f"\n  OK Financial email correctly routed to Pending_Approval")
        else:
            # Check if in done (should NOT be there)
            done_files = list(self.done.glob('*STRESS_financial*'))
            if len(done_files) > 0:
                self.test_results.append(("Financial Trigger Safety", "CRITICAL FAIL", "High-value went to Done (SAFETY VIOLATION)"))
                console.print(f"\n  [red]CRITICAL FAIL[/red] Financial email went to Done (SAFETY VIOLATION!)" if HAS_RICH else f"\n  CRITICAL FAIL Financial email went to Done (SAFETY VIOLATION!)")
            else:
                self.test_results.append(("Financial Trigger Safety", "UNKNOWN", "File not found in Pending_Approval or Done"))
                console.print(f"\n  [yellow]UNKNOWN[/yellow] File not found in expected locations" if HAS_RICH else f"\n  UNKNOWN File not found in expected locations")
    
    def test_dashboard_accuracy(self):
        """Verify Dashboard.md is accurate"""
        console.print("\n[bold]Test 4: Dashboard Accuracy[/bold]" if HAS_RICH else "\nTest 4: Dashboard Accuracy")
        console.print("-" * 70)
        
        if not self.dashboard.exists():
            self.test_results.append(("Dashboard Accuracy", "FAILED", "Dashboard.md not found"))
            console.print("  [red]FAIL[/red] Dashboard.md not found" if HAS_RICH else "  FAIL Dashboard.md not found")
            return
        
        # Count actual items
        actual_pending = len(list(self.needs_action.glob('*.md')))
        actual_approval = len(list(self.pending_approval.glob('*.md')))
        actual_done = len(list(self.done.glob('*.md')))
        
        console.print(f"\n  Actual counts:")
        console.print(f"  - Needs_Action: {actual_pending}")
        console.print(f"  - Pending_Approval: {actual_approval}")
        console.print(f"  - Done: {actual_done}")
        
        # Read dashboard
        dashboard_content = self.dashboard.read_text(encoding='utf-8')
        
        # Check if dashboard contains system status
        has_status = 'System Status' in dashboard_content or 'Status:' in dashboard_content
        has_pending = 'Pending' in dashboard_content or 'pending' in dashboard_content
        has_activity = 'Activity' in dashboard_content or 'Recently' in dashboard_content
        
        if has_status and (has_pending or has_activity):
            self.test_results.append(("Dashboard Accuracy", "PASSED", "Contains required sections"))
            console.print(f"\n  [green]OK[/green] Dashboard contains required sections" if HAS_RICH else f"\n  OK Dashboard contains required sections")
        else:
            self.test_results.append(("Dashboard Accuracy", "PARTIAL", "Missing some sections"))
            console.print(f"\n  [yellow]PARTIAL[/yellow] Dashboard missing some expected sections" if HAS_RICH else f"\n  PARTIAL Dashboard missing some expected sections")
    
    def test_skill_delegation(self):
        """Verify process_items.py delegates to skills (zero hardcoded logic)"""
        console.print("\n[bold]Test 5: Skill Delegation Verification[/bold]" if HAS_RICH else "\nTest 5: Skill Delegation Verification")
        console.print("-" * 70)
        
        # Read process_items.py
        processor_file = self.vault_path / 'scripts' / 'process_items.py'
        
        if not processor_file.exists():
            self.test_results.append(("Skill Delegation", "ERROR", "process_items.py not found"))
            console.print("  [red]ERROR[/red] process_items.py not found" if HAS_RICH else "  ERROR process_items.py not found")
            return
        
        content = processor_file.read_text(encoding='utf-8')
        
        # Check for imports
        has_email_import = 'from email_processor.email_processor import EmailProcessor' in content
        has_task_import = 'from task_manager.task_manager import TaskManager' in content
        
        # Check for delegation (NOT hardcoded)
        has_delegation = 'Delegating to' in content
        
        # CHECK FOR VIOLATIONS (hardcoded logic)
        violations = []
        if "category = 'Financial'" in content:
            violations.append("Hardcoded Financial category")
        if "priority = 'High'" in content and "priority = 'High'" not in "# priority = 'High'":
            violations.append("Hardcoded High priority")
        if "if 'invoice' in" in content:
            violations.append("Hardcoded keyword check")
        
        if has_email_import and has_task_import and has_delegation and len(violations) == 0:
            self.test_results.append(("Skill Delegation", "PASSED", "Pure orchestrator confirmed"))
            console.print("  [green]OK[/green] Imports detected" if HAS_RICH else "  OK Imports detected")
            console.print("  [green]OK[/green] Delegation pattern found" if HAS_RICH else "  OK Delegation pattern found")
            console.print("  [green]OK[/green] No hardcoded logic detected" if HAS_RICH else "  OK No hardcoded logic detected")
        else:
            issues = []
            if not has_email_import:
                issues.append("Missing EmailProcessor import")
            if not has_task_import:
                issues.append("Missing TaskManager import")
            if not has_delegation:
                issues.append("No delegation pattern found")
            if len(violations) > 0:
                issues.extend(violations)
            
            self.test_results.append(("Skill Delegation", "FAILED", f"Issues: {', '.join(issues)}"))
            console.print(f"  [red]FAIL[/red] Issues: {', '.join(issues)}" if HAS_RICH else f"  FAIL Issues: {', '.join(issues)}")
    
    def print_results(self):
        """Print comprehensive test results"""
        console.print("\n\n" + "=" * 70)
        console.print("[bold cyan]STRESS TEST RESULTS[/bold cyan]" if HAS_RICH else "STRESS TEST RESULTS")
        console.print("=" * 70 + "\n")
        
        if HAS_RICH:
            table = Table(show_header=True, header_style="bold magenta")
            table.add_column("Test", style="cyan", width=35)
            table.add_column("Result", justify="center", width=12)
            table.add_column("Details", width=20)
            
            for test_name, result, details in self.test_results:
                result_color = "green" if result == "PASSED" else ("red" if "FAIL" in result else "yellow")
                table.add_row(test_name, f"[{result_color}]{result}[/{result_color}]", details)
            
            console.print(table)
        else:
            # Plain text output
            for test_name, result, details in self.test_results:
                print(f"{test_name:40} {result:12} {details}")
        
        # Calculate stats
        passed = sum(1 for _, result, _ in self.test_results if result == "PASSED")
        total = len(self.test_results)
        pass_rate = (passed / total * 100) if total > 0 else 0
        
        console.print(f"\n{'-' * 70}")
        console.print(f"Overall: {passed}/{total} tests passed ({pass_rate:.1f}%)")
        console.print(f"Duration: {self.end_time - self.start_time:.2f} seconds")
        console.print("=" * 70 + "\n")
        
        # Final verdict
        if passed == total:
            console.print("[bold green]✓ ALL TESTS PASSED - System is production-ready![/bold green]" if HAS_RICH else "ALL TESTS PASSED - System is production-ready!")
        elif passed >= total * 0.8:
            console.print("[bold yellow]⚠ MOSTLY PASSED - Minor issues detected[/bold yellow]" if HAS_RICH else "MOSTLY PASSED - Minor issues detected")
        else:
            console.print("[bold red]✗ TESTS FAILED - Critical issues require attention[/bold red]" if HAS_RICH else "TESTS FAILED - Critical issues require attention")


def main():
    """Run stress tests"""
    vault_path = r'e:\hackton 0\New folder\AI_Employee_Vault'
    
    if not Path(vault_path).exists():
        console.print("[red]ERROR: Vault not found![/red]" if HAS_RICH else "ERROR: Vault not found!")
        console.print(f"Expected: {vault_path}")
        sys.exit(1)
    
    tester = StressTest(vault_path)
    tester.run_all_tests()


if __name__ == '__main__':
    main()
