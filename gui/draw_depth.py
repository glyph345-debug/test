"""
Depth model settings UI
"""
import imgui
from .config import Config


def draw_depth(config: Config):
    """Draw depth settings section"""
    imgui.text("Depth Model Settings")
    imgui.separator()
    
    # Placeholder for depth settings
    imgui.text("Depth model settings will be implemented")
    imgui.text("in a future update.")
    
    # For now, show some basic depth-related settings
    imgui.separator()
    
    # Auto pause settings (related to depth)
    auto_pause_enabled = config.get('auto_pause_enabled', True)
    if imgui.checkbox("Auto Pause Enabled", auto_pause_enabled):
        config.set('auto_pause_enabled', not auto_pause_enabled)
    
    auto_pause_sensitivity = config.get('auto_pause_sensitivity', False)
    if imgui.checkbox("Auto Pause Sensitivity", auto_pause_sensitivity):
        config.set('auto_pause_sensitivity', not auto_pause_sensitivity)