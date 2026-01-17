"""
Mouse settings UI
"""
import imgui
from .config import Config


def draw_mouse(config: Config):
    """Draw mouse settings section"""
    imgui.text("Mouse Settings")
    imgui.separator()
    
    # Aimbot enabled
    aimbot_enabled = config.get('aimbot_enabled', True)
    if imgui.checkbox("Aimbot Enabled", aimbot_enabled):
        config.set('aimbot_enabled', not aimbot_enabled)
    
    # DPI
    dpi = config.get('dpi', 1000)
    changed, new_dpi = imgui.slider_int("DPI", dpi, 100, 10000)
    if changed:
        config.set('dpi', new_dpi)
    
    # Sensitivity
    sensitivity = config.get('sensitivity', 1.0)
    changed, new_sens = imgui.slider_float("Sensitivity", sensitivity, 0.1, 10.0, "%.2f")
    if changed:
        config.set('sensitivity', new_sens)
    
    # X Sensitivity
    sensitivity_x = config.get('sensitivity_x', 1.0)
    changed, new_sens_x = imgui.slider_float("X Sensitivity", sensitivity_x, 0.1, 10.0, "%.2f")
    if changed:
        config.set('sensitivity_x', new_sens_x)
    
    # Y Sensitivity
    sensitivity_y = config.get('sensitivity_y', 1.0)
    changed, new_sens_y = imgui.slider_float("Y Sensitivity", sensitivity_y, 0.1, 10.0, "%.2f")
    if changed:
        config.set('sensitivity_y', new_sens_y)
    
    imgui.separator()
    
    # FOV settings
    fovX = config.get('fovX', 100)
    changed, new_fovx = imgui.slider_int("FOV X", fovX, 10, 360)
    if changed:
        config.set('fovX', new_fovx)
    
    fovY = config.get('fovY', 129)
    changed, new_fovy = imgui.slider_int("FOV Y", fovY, 10, 360)
    if changed:
        config.set('fovY', new_fovy)
    
    # Zoom FOV settings
    zoomFovX = config.get('zoomFovX', 60)
    changed, new_zoom_fovx = imgui.slider_int("Zoom FOV X", zoomFovX, 10, 360)
    if changed:
        config.set('zoomFovX', new_zoom_fovx)
    
    zoomFovY = config.get('zoomFovY', 91)
    changed, new_zoom_fovy = imgui.slider_int("Zoom FOV Y", zoomFovY, 10, 360)
    if changed:
        config.set('zoomFovY', new_zoom_fovy)
    
    imgui.separator()
    
    # Mouse speed settings
    mouseSpeedRandomness = config.get('mouseSpeedRandomness', 0.0)
    changed, new_randomness = imgui.slider_float("Mouse Speed Randomness", mouseSpeedRandomness, 0.0, 1.0, "%.2f")
    if changed:
        config.set('mouseSpeedRandomness', new_randomness)
    
    mouse_speed_profile = config.get('mouse_speed_profile', 5)
    changed, new_profile = imgui.slider_int("Mouse Speed Profile", mouse_speed_profile, 1, 10)
    if changed:
        config.set('mouse_speed_profile', new_profile)
    
    imgui.separator()
    
    # Prediction settings
    predictionInterval = config.get('predictionInterval', 0.01)
    changed, new_pred_interval = imgui.slider_float("Prediction Interval", predictionInterval, 0.001, 0.1, "%.3f")
    if changed:
        config.set('predictionInterval', new_pred_interval)
    
    prediction_futurePositions = config.get('prediction_futurePositions', 1)
    changed, new_future_pos = imgui.slider_int("Future Positions", prediction_futurePositions, 1, 10)
    if changed:
        config.set('prediction_futurePositions', new_future_pos)
    
    draw_futurePositions = config.get('draw_futurePositions', False)
    if imgui.checkbox("Draw Future Positions", draw_futurePositions):
        config.set('draw_futurePositions', not draw_futurePositions)
    
    imgui.separator()
    
    # Easy no recoil settings
    easynorecoil = config.get('easynorecoil', False)
    if imgui.checkbox("Easy No Recoil", easynorecoil):
        config.set('easynorecoil', not easynorecoil)
    
    if easynorecoil:
        easynorecoil_always_active = config.get('easynorecoil_always_active', True)
        if imgui.checkbox("Always Active", easynorecoil_always_active):
            config.set('easynorecoil_always_active', not easynorecoil_always_active)
        
        easynorecoilstrength = config.get('easynorecoilstrength', 0.0)
        changed, new_strength = imgui.slider_float("Strength", easynorecoilstrength, 0.0, 1.0, "%.2f")
        if changed:
            config.set('easynorecoilstrength', new_strength)
    
    imgui.separator()
    
    # Input method
    input_method = config.get('input_method', 'WIN32')
    if imgui.begin_combo("Input Method", input_method):
        for method in ['WIN32', 'GHUB', 'ARDUINO', 'KMBOX_B']:
            if imgui.selectable(method, method == input_method):
                config.set('input_method', method)
        imgui.end_combo()