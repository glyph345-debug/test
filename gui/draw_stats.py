"""
Stats display UI
"""
import imgui
from .config import Config


def draw_stats(config: Config):
    """Draw stats display section"""
    imgui.text("Performance Stats")
    imgui.separator()
    
    # Get stats from config (these would be updated by the main app)
    current_fps = config.get('current_fps', 0)
    detected_objects = config.get('detected_objects', 0)
    inference_time = config.get('inference_time', 0.0)
    preprocessing_time = config.get('preprocessing_time', 0.0)
    postprocessing_time = config.get('postprocessing_time', 0.0)
    
    # Display stats
    imgui.text(f"FPS: {current_fps}")
    imgui.text(f"Detected Objects: {detected_objects}")
    imgui.text(f"Inference Time: {inference_time:.2f} ms")
    imgui.text(f"Preprocessing Time: {preprocessing_time:.2f} ms")
    imgui.text(f"Postprocessing Time: {postprocessing_time:.2f} ms")
    
    imgui.separator()
    
    # Performance metrics
    imgui.text("Performance Metrics:")
    
    # Total frame time
    total_frame_time = inference_time + preprocessing_time + postprocessing_time
    imgui.text(f"Total Frame Time: {total_frame_time:.2f} ms")
    
    # Frame budget (based on target FPS)
    target_fps = config.get('capture_fps', 60)
    frame_budget = 1000.0 / target_fps if target_fps > 0 else 0
    imgui.text(f"Frame Budget: {frame_budget:.2f} ms")
    
    # Performance indicator
    if total_frame_time > 0 and frame_budget > 0:
        performance_ratio = total_frame_time / frame_budget
        if performance_ratio < 0.8:
            imgui.text_colored((0, 1, 0, 1), "Performance: Excellent")
        elif performance_ratio < 1.0:
            imgui.text_colored((0, 1, 1, 1), "Performance: Good")
        elif performance_ratio < 1.2:
            imgui.text_colored((1, 1, 0, 1), "Performance: Acceptable")
        else:
            imgui.text_colored((1, 0, 0, 1), "Performance: Poor")
    
    imgui.separator()
    
    # System information
    imgui.text("System Information:")
    imgui.text(f"Backend: {config.get('backend', 'Unknown')}")
    imgui.text(f"Model: {config.get('ai_model', 'Unknown')}")
    imgui.text(f"Capture Method: {config.get('capture_method', 'Unknown')}")
    imgui.text(f"Resolution: {config.get('detection_resolution', 'Unknown')}x{config.get('detection_resolution', 'Unknown')}")
    
    imgui.separator()
    
    # Memory usage (placeholder)
    imgui.text("Memory Usage:")
    imgui.text("GPU Memory: N/A")  # Would be populated by actual GPU stats
    imgui.text("CPU Memory: N/A")  # Would be populated by actual CPU stats