#!/usr/bin/env python3
"""
Main entry point for the PyImGui overlay application
"""
import sys
import os
import argparse

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.overlay import create_overlay
from gui.config import Config


def main():
    parser = argparse.ArgumentParser(description="PyImGui Overlay for Zelesis AI")
    parser.add_argument("--test", action="store_true", help="Run in test mode")
    parser.add_argument("--config", default="config.ini", help="Path to config file")
    args = parser.parse_args()
    
    print("Starting Zelesis AI PyImGui Overlay...")
    
    try:
        # Create config instance
        config = Config(args.config)
        print(f"Loaded config from {config.config_path}")
        
        # Create and run overlay
        overlay = create_overlay()
        print("Overlay created successfully")
        
        if args.test:
            print("Running in test mode...")
            # In test mode, run for a short time then exit
            import threading
            import time
            
            def run_for_time():
                time.sleep(10)  # Run for 10 seconds
                overlay.stop()
            
            timer_thread = threading.Thread(target=run_for_time, daemon=True)
            timer_thread.start()
        
        # Run the overlay
        overlay.run()
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    print("Overlay shutdown complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())