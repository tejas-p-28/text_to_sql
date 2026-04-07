#!/usr/bin/env python3
"""
Test runner script for the Text-to-SQL application
"""

import subprocess
import sys
import os
from pathlib import Path

def run_tests():
    """Run the test suite"""
    print("Running tests for Text-to-SQL application...")

    # Change to project root directory
    project_root = Path(__file__).parent.parent
    os.chdir(project_root)

    # Run pytest with coverage
    cmd = [
        sys.executable, "-m", "pytest",
        "--verbose",
        "--tb=short",
        "--cov=app",
        "--cov-report=term-missing",
        "--cov-report=html:htmlcov",
        "tests/"
    ]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True)

        # Print output
        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print("Errors:", result.stderr)

        # Check result
        if result.returncode == 0:
            print("✅ All tests passed!")
            return True
        else:
            print(f"❌ Tests failed with exit code {result.returncode}")
            return False

    except FileNotFoundError:
        print("❌ pytest not found. Please install test dependencies:")
        print("   pip install pytest pytest-cov")
        return False

def run_specific_test(test_file):
    """Run a specific test file"""
    print(f"Running specific test: {test_file}")

    project_root = Path(__file__).parent.parent
    os.chdir(project_root)

    cmd = [sys.executable, "-m", "pytest", f"tests/{test_file}", "--verbose", "--tb=short"]

    result = subprocess.run(cmd)
    return result.returncode == 0

def run_linting():
    """Run code linting"""
    print("Running code linting...")

    project_root = Path(__file__).parent.parent
    os.chdir(project_root)

    try:
        # Run flake8
        result = subprocess.run([
            sys.executable, "-m", "flake8",
            "app/", "tests/",
            "--max-line-length=100",
            "--extend-ignore=E203,W503"
        ], capture_output=True, text=True)

        if result.returncode == 0:
            print("✅ Linting passed!")
            return True
        else:
            print("❌ Linting failed:")
            print(result.stdout)
            print(result.stderr)
            return False

    except FileNotFoundError:
        print("❌ flake8 not found. Please install:")
        print("   pip install flake8")
        return False

def run_formatting():
    """Run code formatting check"""
    print("Running code formatting check...")

    project_root = Path(__file__).parent.parent
    os.chdir(project_root)

    try:
        # Check black formatting
        result = subprocess.run([
            sys.executable, "-m", "black",
            "--check",
            "--diff",
            "app/", "tests/"
        ], capture_output=True, text=True)

        if result.returncode == 0:
            print("✅ Code formatting is correct!")
            return True
        else:
            print("❌ Code formatting issues found:")
            print(result.stdout)
            return False

    except FileNotFoundError:
        print("❌ black not found. Please install:")
        print("   pip install black")
        return False

def main():
    """Main function"""
    import argparse

    parser = argparse.ArgumentParser(description="Run tests and quality checks")
    parser.add_argument("--test", help="Run specific test file")
    parser.add_argument("--lint", action="store_true", help="Run linting only")
    parser.add_argument("--format", action="store_true", help="Run formatting check only")
    parser.add_argument("--no-quality", action="store_true", help="Skip quality checks")

    args = parser.parse_args()

    success = True

    if args.test:
        success &= run_specific_test(args.test)
    elif args.lint:
        success &= run_linting()
    elif args.format:
        success &= run_formatting()
    else:
        # Run full test suite
        success &= run_tests()

        if not args.no_quality:
            success &= run_linting()
            success &= run_formatting()

    if success:
        print("\n🎉 All checks passed!")
    else:
        print("\n💥 Some checks failed!")

    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)