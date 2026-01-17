"""
Game overlay settings UI
"""
import imgui
from .config import Config


def draw_game_overlay(config: Config):
    """Draw game overlay settings section"""
    imgui.text("Game Overlay Settings")
    imgui.separator()
    
    # UI Color settings
    imgui.text("UI Color")
    
    ui_color_hue = config.get('ui_color_hue', 227)
    changed, new_hue = imgui.slider_int("Hue", ui_color_hue, 0, 360)
    if changed:
        config.set('ui_color_hue', new_hue)
    
    ui_color_saturation = config.get('ui_color_saturation', 184)
    changed, new_sat = imgui.slider_int("Saturation", ui_color_saturation, 0, 255)
    if changed:
        config.set('ui_color_saturation', new_sat)
    
    ui_color_brightness = config.get('ui_color_brightness', 255)
    changed, new_bright = imgui.slider_int("Brightness", ui_color_brightness, 0, 255)
    if changed:
        config.set('ui_color_brightness', new_bright)
    
    imgui.separator()
    
    # Display options
    show_boxes = config.get('show_boxes', True)
    if imgui.checkbox("Show Boxes", show_boxes):
        config.set('show_boxes', not show_boxes)
    
    show_tracer_lines = config.get('show_tracer_lines', True)
    if imgui.checkbox("Show Tracer Lines", show_tracer_lines):
        config.set('show_tracer_lines', not show_tracer_lines)
    
    show_detection_window = config.get('show_detection_window', True)
    if imgui.checkbox("Show Detection Window", show_detection_window):
        config.set('show_detection_window', not show_detection_window)
    
    show_fps = config.get('show_fps', True)
    if imgui.checkbox("Show FPS", show_fps):
        config.set('show_fps', not show_fps)
    
    fps_top_left = config.get('fps_top_left', True)
    if imgui.checkbox("FPS Top Left", fps_top_left):
        config.set('fps_top_left', not fps_top_left)
    
    imgui.separator()
    
    # Line thickness
    line_thickness = config.get('line_thickness', 2)
    changed, new_thickness = imgui.slider_int("Line Thickness", line_thickness, 1, 10)
    if changed:
        config.set('line_thickness', new_thickness)
    
    # Box style
    box_style = config.get('box_style', 2)
    changed, new_style = imgui.slider_int("Box Style", box_style, 0, 5)
    if changed:
        config.set('box_style', new_style)
    
    # Stay on top
    zelesis_stays_on_top = config.get('zelesis_stays_on_top', False)
    if imgui.checkbox("Stay on Top", zelesis_stays_on_top):
        config.set('zelesis_stays_on_top', not zelesis_stays_on_top)
    
    imgui.separator()
    
    # Target highlighting
    show_target_highlight = config.get('show_target_highlight', True)
    if imgui.checkbox("Show Target Highlight", show_target_highlight):
        config.set('show_target_highlight', not show_target_highlight)
    
    if show_target_highlight:
        target_color_r = config.get('target_color_r', 245)
        changed, new_r = imgui.slider_int("Target Color R", target_color_r, 0, 255)
        if changed:
            config.set('target_color_r', new_r)
        
        target_color_g = config.get('target_color_g', 66)
        changed, new_g = imgui.slider_int("Target Color G", target_color_g, 0, 255)
        if changed:
            config.set('target_color_g', new_g)
        
        target_color_b = config.get('target_color_b', 66)
        changed, new_b = imgui.slider_int("Target Color B", target_color_b, 0, 255)
        if changed:
            config.set('target_color_b', new_b)
    
    show_confidence = config.get('show_confidence', True)
    if imgui.checkbox("Show Confidence", show_confidence):
        config.set('show_confidence', not show_confidence)
    
    imgui.separator()
    
    # Crosshair settings
    show_crosshair = config.get('show_crosshair', False)
    if imgui.checkbox("Show Crosshair", show_crosshair):
        config.set('show_crosshair', not show_crosshair)
    
    if show_crosshair:
        crosshair_color_r = config.get('crosshair_color_r', 255)
        changed, new_r = imgui.slider_int("Crosshair Color R", crosshair_color_r, 0, 255)
        if changed:
            config.set('crosshair_color_r', new_r)
        
        crosshair_color_g = config.get('crosshair_color_g', 255)
        changed, new_g = imgui.slider_int("Crosshair Color G", crosshair_color_g, 0, 255)
        if changed:
            config.set('crosshair_color_g', new_g)
        
        crosshair_color_b = config.get('crosshair_color_b', 255)
        changed, new_b = imgui.slider_int("Crosshair Color B", crosshair_color_b, 0, 255)
        if changed:
            config.set('crosshair_color_b', new_b)
        
        crosshair_length = config.get('crosshair_length', 5)
        changed, new_length = imgui.slider_int("Crosshair Length", crosshair_length, 1, 20)
        if changed:
            config.set('crosshair_length', new_length)
        
        crosshair_thickness = config.get('crosshair_thickness', 2)
        changed, new_thick = imgui.slider_int("Crosshair Thickness", crosshair_thickness, 1, 10)
        if changed:
            config.set('crosshair_thickness', new_thick)
        
        crosshair_spacing = config.get('crosshair_spacing', 3)
        changed, new_spacing = imgui.slider_int("Crosshair Spacing", crosshair_spacing, 1, 20)
        if changed:
            config.set('crosshair_spacing', new_spacing)
    
    imgui.separator()
    
    # Overlay opacity
    overlay_opacity = config.get('overlay_opacity', 255)
    changed, new_opacity = imgui.slider_int("Overlay Opacity", overlay_opacity, 0, 255)
    if changed:
        config.set('overlay_opacity', new_opacity)
    
    imgui.separator()
    
    # Visual overlay colors
    imgui.text("Visual Overlay Colors")
    
    box_color_r = config.get('box_color_r', 126)
    changed, new_r = imgui.slider_int("Box Color R", box_color_r, 0, 255)
    if changed:
        config.set('box_color_r', new_r)
    
    box_color_g = config.get('box_color_g', 245)
    changed, new_g = imgui.slider_int("Box Color G", box_color_g, 0, 255)
    if changed:
        config.set('box_color_g', new_g)
    
    box_color_b = config.get('box_color_b', 66)
    changed, new_b = imgui.slider_int("Box Color B", box_color_b, 0, 255)
    if changed:
        config.set('box_color_b', new_b)
    
    tracer_color_r = config.get('tracer_color_r', 255)
    changed, new_r = imgui.slider_int("Tracer Color R", tracer_color_r, 0, 255)
    if changed:
        config.set('tracer_color_r', new_r)
    
    tracer_color_g = config.get('tracer_color_g', 112)
    changed, new_g = imgui.slider_int("Tracer Color G", tracer_color_g, 0, 255)
    if changed:
        config.set('tracer_color_g', new_g)
    
    tracer_color_b = config.get('tracer_color_b', 231)
    changed, new_b = imgui.slider_int("Tracer Color B", tracer_color_b, 0, 255)
    if changed:
        config.set('tracer_color_b', new_b)
    
    detection_window_color_r = config.get('detection_window_color_r', 255)
    changed, new_r = imgui.slider_int("Detection Window Color R", detection_window_color_r, 0, 255)
    if changed:
        config.set('detection_window_color_r', new_r)
    
    detection_window_color_g = config.get('detection_window_color_g', 255)
    changed, new_g = imgui.slider_int("Detection Window Color G", detection_window_color_g, 0, 255)
    if changed:
        config.set('detection_window_color_g', new_g)
    
    detection_window_color_b = config.get('detection_window_color_b', 255)
    changed, new_b = imgui.slider_int("Detection Window Color B", detection_window_color_b, 0, 255)
    if changed:
        config.set('detection_window_color_b', new_b)