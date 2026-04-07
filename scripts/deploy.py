#!/usr/bin/env python3
"""
Deployment script for the Text-to-SQL application
"""

import os
import subprocess
import sys
from pathlib import Path

def check_requirements():
    """Check if all requirements are met for deployment"""
    print("Checking deployment requirements...")

    # Check if .env exists
    if not Path(".env").exists():
        print("❌ .env file not found. Please create it with your configuration.")
        return False

    # Check if database exists
    if not Path("data/chinook.db").exists():
        print("❌ Database not found. Run setup_database.py first.")
        return False

    # Check if all Python dependencies are installed
    try:
        import streamlit
        import pandas
        import plotly
        import langchain
        import langchain_openai
        import python_dotenv
        print("✅ Python dependencies are installed")
    except ImportError as e:
        print(f"❌ Missing Python dependency: {e}")
        print("Run: pip install -r requirements.txt")
        return False

    return True

def run_pre_deployment_checks():
    """Run pre-deployment checks"""
    print("Running pre-deployment checks...")

    # Run tests
    print("Running tests...")
    result = subprocess.run([
        sys.executable, "scripts/run_tests.py", "--no-quality"
    ], capture_output=True, text=True)

    if result.returncode != 0:
        print("❌ Tests failed:")
        print(result.stdout)
        print(result.stderr)
        return False

    print("✅ Tests passed")
    return True

def deploy_local():
    """Deploy locally"""
    print("Starting local deployment...")

    try:
        # Set environment variables
        env = os.environ.copy()
        env["STREAMLIT_SERVER_HEADLESS"] = "true"
        env["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"

        # Start Streamlit
        cmd = [
            sys.executable, "-m", "streamlit", "run", "app/main.py",
            "--server.port", "8501",
            "--server.address", "0.0.0.0"
        ]

        print("🚀 Starting application on http://localhost:8501")
        print("Press Ctrl+C to stop")

        subprocess.run(cmd, env=env)

    except KeyboardInterrupt:
        print("\n👋 Application stopped")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        return False

    return True

def deploy_streamlit_cloud():
    """Instructions for Streamlit Cloud deployment"""
    print("Streamlit Cloud Deployment Instructions:")
    print("1. Push your code to a GitHub repository")
    print("2. Go to https://share.streamlit.io/")
    print("3. Connect your GitHub repository")
    print("4. Set the main file path to: app/main.py")
    print("5. Add secrets in Streamlit Cloud:")
    print("   - OPENAI_API_KEY: your_openai_api_key")
    print("   - DATABASE_PATH: data/chinook.db")
    print("6. Deploy!")

def deploy_docker():
    """Instructions for Docker deployment"""
    print("Docker Deployment Instructions:")
    print("1. Create a Dockerfile in the project root")
    print("2. Build the image: docker build -t text-to-sql .")
    print("3. Run the container: docker run -p 8501:8501 text-to-sql")

def main():
    """Main deployment function"""
    import argparse

    parser = argparse.ArgumentParser(description="Deploy the Text-to-SQL application")
    parser.add_argument(
        "target",
        choices=["local", "streamlit-cloud", "docker"],
        help="Deployment target"
    )
    parser.add_argument(
        "--skip-checks",
        action="store_true",
        help="Skip pre-deployment checks"
    )

    args = parser.parse_args()

    # Run checks
    if not args.skip_checks:
        if not check_requirements():
            return False

        if not run_pre_deployment_checks():
            return False

    # Deploy based on target
    if args.target == "local":
        success = deploy_local()
    elif args.target == "streamlit-cloud":
        deploy_streamlit_cloud()
        success = True
    elif args.target == "docker":
        deploy_docker()
        success = True

    return success

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n👋 Deployment cancelled")
        sys.exit(1)