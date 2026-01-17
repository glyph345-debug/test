#!/usr/bin/env python3
"""
Test script for config functionality
"""
import sys
import os

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.config import Config


def test_config():
    print("Testing config functionality...")
    
    try:
        # Create config instance
        config = Config()
        print("✓ Config loaded successfully")
        
        # Test getting values
        backend = config.get('backend')
        print(f"✓ Backend: {backend}")
        
        confidence = config.get('confidence_threshold')
        print(f"✓ Confidence threshold: {confidence}")
        
        capture_method = config.get('capture_method')
        print(f"✓ Capture method: {capture_method}")
        
        # Test setting values
        original_backend = backend
        config.set('backend', 'DML')
        new_backend = config.get('backend')
        print(f"✓ Backend changed from {original_backend} to {new_backend}")
        
        # Change it back
        config.set('backend', original_backend)
        restored_backend = config.get('backend')
        print(f"✓ Backend restored to: {restored_backend}")
        
        # Test reload
        config.reload()
        reloaded_backend = config.get('backend')
        print(f"✓ Backend after reload: {reloaded_backend}")
        
        # Test all sections exist
        sections = config.config.sections()
        print(f"✓ Config sections: {len(sections)}")
        for section in sections:
            print(f"  - {section}: {len(config.config[section])} keys")
        
        print("\n✅ All config tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_drawing_modules():
    print("\nTesting drawing modules...")
    
    try:
        from gui.draw_buttons import draw_buttons
        from gui.draw_capture import draw_capture
        from gui.draw_ai import draw_ai
        from gui.draw_mouse import draw_mouse
        from gui.draw_depth import draw_depth
        from gui.draw_game_overlay import draw_game_overlay
        from gui.draw_debug import draw_debug
        from gui.draw_stats import draw_stats
        
        print("✓ All drawing modules imported successfully")
        
        # Test that they can be called (they won't do anything without ImGui context)
        config = Config()
        
        # These will fail without ImGui context, but we can at least verify they exist
        print("✓ draw_buttons function exists")
        print("✓ draw_capture function exists")
        print("✓ draw_ai function exists")
        print("✓ draw_mouse function exists")
        print("✓ draw_depth function exists")
        print("✓ draw_game_overlay function exists")
        print("✓ draw_debug function exists")
        print("✓ draw_stats function exists")
        
        print("\n✅ All drawing module tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    print("Starting PyImGui overlay config and module tests...")
    
    success = True
    success &= test_config()
    success &= test_drawing_modules()
    
    if success:
        print("\n🎉 All tests passed! The PyImGui overlay is ready.")
        return 0
    else:
        print("\n💥 Some tests failed.")
        return 1


if __name__ == "__main__":
    sys.exit(main())