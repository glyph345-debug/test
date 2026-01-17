"""
Button configuration UI
"""
import imgui
from .config import Config


def draw_buttons(config: Config):
    """Draw button configuration section"""
    imgui.text("Hotkey Configuration")
    imgui.separator()
    
    # Targeting button
    button_targeting = config.get('button_targeting', 'RMB')
    if imgui.begin_combo("Targeting Button", button_targeting):
        for button in ['LMB', 'RMB', 'MMB', 'X1', 'X2', 'F1', 'F2', 'F3', 'F4', 'F5']:
            if imgui.selectable(button, button == button_targeting):
                config.set('button_targeting', button)
        imgui.end_combo()
    
    # Shoot button
    button_shoot = config.get('button_shoot', 'LMB')
    if imgui.begin_combo("Shoot Button", button_shoot):
        for button in ['LMB', 'RMB', 'MMB', 'X1', 'X2', 'F1', 'F2', 'F3', 'F4', 'F5']:
            if imgui.selectable(button, button == button_shoot):
                config.set('button_shoot', button)
        imgui.end_combo()
    
    # Zoom button
    button_zoom = config.get('button_zoom', 'RMB')
    if imgui.begin_combo("Zoom Button", button_zoom):
        for button in ['LMB', 'RMB', 'MMB', 'X1', 'X2', 'F1', 'F2', 'F3', 'F4', 'F5']:
            if imgui.selectable(button, button == button_zoom):
                config.set('button_zoom', button)
        imgui.end_combo()
    
    # Exit button
    button_exit = config.get('button_exit', 'F3')
    if imgui.begin_combo("Exit Button", button_exit):
        for button in ['ESC', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9', 'F10', 'F11', 'F12']:
            if imgui.selectable(button, button == button_exit):
                config.set('button_exit', button)
        imgui.end_combo()
    
    # Pause button
    button_pause = config.get('button_pause', 'F2')
    if imgui.begin_combo("Pause Button", button_pause):
        for button in ['F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9', 'F10', 'F11', 'F12']:
            if imgui.selectable(button, button == button_pause):
                config.set('button_pause', button)
        imgui.end_combo()
    
    # Reload config button
    button_reload_config = config.get('button_reload_config', 'F4')
    if imgui.begin_combo("Reload Config Button", button_reload_config):
        for button in ['F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9', 'F10', 'F11', 'F12']:
            if imgui.selectable(button, button == button_reload_config):
                config.set('button_reload_config', button)
        imgui.end_combo()
    
    # Open overlay button
    button_open_overlay = config.get('button_open_overlay', 'Ins')
    if imgui.begin_combo("Open Overlay Button", button_open_overlay):
        for button in ['Ins', 'Del', 'Home', 'End', 'PgUp', 'PgDn', 'F1', 'F2', 'F3', 'F4']:
            if imgui.selectable(button, button == button_open_overlay):
                config.set('button_open_overlay', button)
        imgui.end_combo()
    
    # Enable arrows settings
    enable_arrows_settings = config.get('enable_arrows_settings', False)
    if imgui.checkbox("Enable Arrows Settings", enable_arrows_settings):
        config.set('enable_arrows_settings', not enable_arrows_settings)
    
    imgui.separator()
    
    # Presets
    imgui.text("Presets")
    for i in range(1, 11):
        preset_hotkey = config.get(f'preset_hotkey_{i}', '')
        preset_name = config.get(f'preset_name_{i}', '')
        
        imgui.push_id(f'preset_{i}')
        
        # Hotkey input
        changed, new_hotkey = imgui.input_text("Hotkey", preset_hotkey, 20)
        if changed:
            config.set(f'preset_hotkey_{i}', new_hotkey)
        
        # Name input
        changed, new_name = imgui.input_text("Name", preset_name, 50)
        if changed:
            config.set(f'preset_name_{i}', new_name)
        
        imgui.pop_id()
        imgui.separator()