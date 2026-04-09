"""
SRTF Scheduler - Verification Script

This script verifies that the application is properly set up and ready to run.
Run this file to perform system checks.
"""

import sys
import os
from pathlib import Path

GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
END = '\033[0m'


def print_header(text):
    """Print a formatted header."""
    print(f"\n{BLUE}{'=' * 70}{END}")
    print(f"{BLUE}{text.center(70)}{END}")
    print(f"{BLUE}{'=' * 70}{END}\n")


def print_check(condition, message):
    """Print a check result."""
    symbol = f"{GREEN}✓{END}" if condition else f"{RED}✗{END}"
    print(f"{symbol} {message}")
    return condition


def check_python_version():
    """Check Python version."""
    version = sys.version_info
    required = (3, 6)
    condition = (version.major, version.minor) >= required
    print_check(condition, f"Python {version.major}.{version.minor}.{version.micro} (Required: 3.6+)")
    return condition


def check_tkinter():
    """Check if Tkinter is available."""
    try:
        import tkinter
        print_check(True, "Tkinter library available")
        return True
    except ImportError:
        print_check(False, "Tkinter library NOT available (install: python3-tk)")
        return False


def check_project_structure():
    """Check if all project files exist."""
    base_path = Path(__file__).parent
    
    required_files = {
        'main.py': 'Main entry point',
        'README.md': 'Project documentation',
        'USER_GUIDE.md': 'User guide',
        'DEVELOPER_NOTES.md': 'Developer documentation',
        'example_usage.py': 'Example usage script',
        'requirements.txt': 'Requirements file',
        'scheduler/__init__.py': 'Scheduler package init',
        'scheduler/sjf_preemptive.py': 'Algorithm implementation',
        'ui/__init__.py': 'UI package init',
        'ui/app.py': 'GUI application',
    }
    
    all_exist = True
    print("Checking project structure:")
    for file_path, description in required_files.items():
        full_path = base_path / file_path
        exists = full_path.exists()
        all_exist = all_exist and exists
        print_check(exists, f"{file_path:<40} - {description}")
    
    return all_exist


def check_module_imports():
    """Check if all modules can be imported."""
    base_path = Path(__file__).parent
    sys.path.insert(0, str(base_path))
    
    print("Checking module imports:")
    
    checks = []
    
    try:
        from scheduler.sjf_preemptive import Process, SJFPreemptive
        checks.append(print_check(True, "scheduler.sjf_preemptive imported successfully"))
    except Exception as e:
        checks.append(print_check(False, f"scheduler.sjf_preemptive: {str(e)}"))
    
    try:
        from ui.app import SchedulerApp
        checks.append(print_check(True, "ui.app imported successfully"))
    except Exception as e:
        checks.append(print_check(False, f"ui.app: {str(e)}"))
    
    return all(checks)


def check_algorithm_functionality():
    """Test the algorithm with a simple example."""
    base_path = Path(__file__).parent
    sys.path.insert(0, str(base_path))
    
    print("Checking algorithm functionality:")
    
    try:
        from scheduler.sjf_preemptive import Process, SJFPreemptive
        

        processes = [
            Process("P1", 0, 5),
            Process("P2", 0, 3),
            Process("P3", 0, 2)
        ]
        

        scheduler = SJFPreemptive(processes)
        results, gantt_text, timeline = scheduler.run()
        

        if (results[0].completion_time == 10 and  # P1: 5+3+2
            results[1].completion_time == 5 and   # P2: 3+2
            results[2].completion_time == 2):     # P3: 2
            print_check(True, "Algorithm produces correct results")
            return True
        else:
            print_check(False, "Algorithm results incorrect")
            print(f"  P1 CT: {results[0].completion_time} (expected 10)")
            print(f"  P2 CT: {results[1].completion_time} (expected 5)")
            print(f"  P3 CT: {results[2].completion_time} (expected 2)")
            return False
    
    except Exception as e:
        print_check(False, f"Algorithm test failed: {str(e)}")
        return False


def check_file_readability():
    """Check if key files are readable."""
    base_path = Path(__file__).parent
    
    print("Checking file readability:")
    
    files_to_check = [
        'main.py',
        'scheduler/sjf_preemptive.py',
        'ui/app.py'
    ]
    
    checks = []
    for file_path in files_to_check:
        try:
            full_path = base_path / file_path
            with open(full_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if len(content) > 0:
                    checks.append(print_check(True, f"{file_path} is readable ({len(content)} bytes)"))
                else:
                    checks.append(print_check(False, f"{file_path} is empty"))
        except Exception as e:
            checks.append(print_check(False, f"{file_path}: {str(e)}"))
    
    return all(checks)


def main():
    """Run all verification checks."""
    print_header("SRTF CPU Scheduler - System Verification")
    
    checks = {
        'Python Version': check_python_version(),
        'Tkinter Library': check_tkinter(),
        'Project Structure': check_project_structure(),
        'Module Imports': check_module_imports(),
        'Algorithm Functionality': check_algorithm_functionality(),
        'File Readability': check_file_readability(),
    }
    

    print_header("Verification Summary")
    
    passed = sum(1 for v in checks.values() if v)
    total = len(checks)
    
    print("Results:")
    for check_name, result in checks.items():
        symbol = f"{GREEN}PASS{END}" if result else f"{RED}FAIL{END}"
        print(f"  {check_name:<30} {symbol}")
    
    print(f"\n{'Total:'.ljust(30)} {passed}/{total} checks passed")
    
    if passed == total:
        print(f"\n{GREEN}✓ All checks passed! Application is ready to run.{END}")
        print(f"\n{YELLOW}To start the application, run:{END}")
        print(f"{BLUE}  python main.py{END}")
        print(f"\n{YELLOW}To see algorithm examples, run:{END}")
        print(f"{BLUE}  python example_usage.py{END}")
        return 0
    else:
        print(f"\n{RED}✗ Some checks failed. Please review the errors above.{END}")
        print(f"\n{YELLOW}Common solutions:{END}")
        print(f"  - Python not found: Install Python 3.6+")
        print(f"  - Tkinter not found: Run 'python -m tkinter' to test")
        print(f"  - Files missing: Ensure all files are in correct directories")
        return 1


if __name__ == "__main__":
    sys.exit(main())
