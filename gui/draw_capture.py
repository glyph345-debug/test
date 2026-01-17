"""
Capture settings UI
"""
import imgui
from .config import Config


def draw_capture(config: Config):
    """Draw capture settings section"""
    imgui.text("Capture Settings")
    imgui.separator()
    
    # Capture method
    capture_method = config.get('capture_method', 'duplication_api')
    if imgui.begin_combo("Capture Method", capture_method):
        for method in ['duplication_api', 'winrt']:
            if imgui.selectable(method, method == capture_method):
                config.set('capture_method', method)
        imgui.end_combo()
    
    # Detection resolution
    detection_resolution = config.get('detection_resolution', 320)
    changed, new_res = imgui.slider_int("Detection Resolution", detection_resolution, 160, 1920)
    if changed:
        config.set('detection_resolution', new_res)
    
    # Normal FOV circle size
    normal_fov_circle_size = config.get('normal_fov_circle_size', 320)
    changed, new_fov = imgui.slider_int("Normal FOV Circle Size", normal_fov_circle_size, 100, 1920)
    if changed:
        config.set('normal_fov_circle_size', new_fov)
    
    # ADS FOV circle size
    ads_fov_circle_size = config.get('ads_fov_circle_size', 320)
    changed, new_ads_fov = imgui.slider_int("ADS FOV Circle Size", ads_fov_circle_size, 100, 1920)
    if changed:
        config.set('ads_fov_circle_size', new_ads_fov)
    
    # Use separate ADS FOV
    use_seperate_ads_fov = config.get('use_seperate_ads_fov', False)
    if imgui.checkbox("Use Separate ADS FOV", use_seperate_ads_fov):
        config.set('use_seperate_ads_fov', not use_seperate_ads_fov)
    
    # Capture FPS
    capture_fps = config.get('capture_fps', 60)
    changed, new_fps = imgui.slider_int("Capture FPS", capture_fps, 1, 144)
    if changed:
        config.set('capture_fps', new_fps)
    
    # Capture use CUDA
    capture_use_cuda = config.get('capture_use_cuda', False)
    if imgui.checkbox("Use CUDA for Capture", capture_use_cuda):
        config.set('capture_use_cuda', not capture_use_cuda)
    
    # Monitor index
    monitor_idx = config.get('monitor_idx', 0)
    changed, new_monitor = imgui.slider_int("Monitor Index", monitor_idx, 0, 10)
    if changed:
        config.set('monitor_idx', new_monitor)
    
    # Circle mask
    circle_mask = config.get('circle_mask', True)
    if imgui.checkbox("Circle Mask", circle_mask):
        config.set('circle_mask', not circle_mask)
    
    imgui.separator()
    
    # Custom area settings
    show_custom_area = config.get('show_custom_area', False)
    if imgui.checkbox("Show Custom Area", show_custom_area):
        config.set('show_custom_area', not show_custom_area)
    
    if show_custom_area:
        custom_area_extra_width = config.get('custom_area_extra_width', 10)
        changed, new_width = imgui.slider_int("Custom Area Extra Width", custom_area_extra_width, 0, 100)
        if changed:
            config.set('custom_area_extra_width', new_width)
    
    # Export masks
    export_masks = config.get('export_masks', False)
    if imgui.checkbox("Export Masks", export_masks):
        config.set('export_masks', not export_masks)