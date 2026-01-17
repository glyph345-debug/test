#!/usr/bin/env python3
"""
Test script for PyImGui overlay
"""
import sys
import os

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.overlay import create_overlay
from gui.config import Config


def main():
    print("Starting PyImGui overlay test...")
    
    try:
        # Create config instance
        config = Config()
        print(f"Loaded config from {config.config_path}")
        
        # Create and run overlay
        overlay = create_overlay()
        print("Overlay created successfully")
        
        # Run the overlay
        overlay.run()
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    print("Overlay test completed")
    return 0


if __name__ == "__main__":
    sys.exit(main())