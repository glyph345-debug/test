"""
Debug settings UI
"""
import imgui
from .config import Config


def draw_debug(config: Config):
    """Draw debug settings section"""
    imgui.text("Debug Settings")
    imgui.separator()
    
    # Show FPS (already in overlay settings, but include here for debug)
    show_fps = config.get('show_fps', True)
    if imgui.checkbox("Show FPS", show_fps):
        config.set('show_fps', not show_fps)
    
    # Verbose logging
    verbose = config.get('verbose', False)  # This might not exist in config, so provide default
    if imgui.checkbox("Verbose Logging", verbose):
        config.set('verbose', not verbose)
    
    imgui.separator()
    
    # Screenshot button
    if imgui.button("Take Screenshot"):
        imgui.open_popup("screenshot_popup")
    
    if imgui.begin_popup("screenshot_popup"):
        imgui.text("Screenshot functionality")
        imgui.text("will be implemented in")
        imgui.text("a future update.")
        imgui.end_popup()
    
    imgui.separator()
    
    # Debug information
    imgui.text("Debug Information:")
    imgui.text(f"Current FPS: {config.get('current_fps', 0)}")  # This would be set by the main app
    imgui.text(f"Detected Objects: {config.get('detected_objects', 0)}")  # This would be set by the main app
    imgui.text(f"Backend: {config.get('backend', 'Unknown')}")
    imgui.text(f"Model: {config.get('ai_model', 'Unknown')}")
    
    imgui.separator()
    
    # Advanced debug options
    if imgui.collapsing_header("Advanced Debug Options"):
        imgui.text("Advanced debug options will be")
        imgui.text("implemented in future updates.")