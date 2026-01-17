"""
AI settings UI
"""
import imgui
from .config import Config


def draw_ai(config: Config):
    """Draw AI settings section"""
    imgui.text("AI Settings")
    imgui.separator()
    
    # Backend selection
    backend = config.get('backend', 'TRT')
    if imgui.begin_combo("Backend", backend):
        for b in ['TRT', 'DML', 'CPU']:
            if imgui.selectable(b, b == backend):
                config.set('backend', b)
        imgui.end_combo()
    
    # DML device ID (only show if DML backend)
    if backend == 'DML':
        dml_device_id = config.get('dml_device_id', 0)
        changed, new_id = imgui.slider_int("DML Device ID", dml_device_id, 0, 10)
        if changed:
            config.set('dml_device_id', new_id)
    
    # AI model
    ai_model = config.get('ai_model', 'Zelesis.engine')
    changed, new_model = imgui.input_text("AI Model", ai_model, 100)
    if changed:
        config.set('ai_model', new_model)
    
    # Confidence threshold
    confidence_threshold = config.get('confidence_threshold', 0.15)
    changed, new_conf = imgui.slider_float("Confidence Threshold", confidence_threshold, 0.01, 1.0, "%.2f")
    if changed:
        config.set('confidence_threshold', new_conf)
    
    # NMS threshold
    nms_threshold = config.get('nms_threshold', 0.50)
    changed, new_nms = imgui.slider_float("NMS Threshold", nms_threshold, 0.01, 1.0, "%.2f")
    if changed:
        config.set('nms_threshold', new_nms)
    
    # Max detections
    max_detections = config.get('max_detections', 100)
    changed, new_max = imgui.slider_int("Max Detections", max_detections, 10, 500)
    if changed:
        config.set('max_detections', new_max)
    
    # Postprocess method
    postprocess = config.get('postprocess', 'yolo12')
    if imgui.begin_combo("Postprocess Method", postprocess):
        for method in ['yolo12', 'yolo8', 'yolo6']:
            if imgui.selectable(method, method == postprocess):
                config.set('postprocess', method)
        imgui.end_combo()
    
    imgui.separator()
    
    # Export options
    export_enable_fp8 = config.get('export_enable_fp8', False)
    if imgui.checkbox("Enable FP8 Export", export_enable_fp8):
        config.set('export_enable_fp8', not export_enable_fp8)
    
    export_enable_fp16 = config.get('export_enable_fp16', True)
    if imgui.checkbox("Enable FP16 Export", export_enable_fp16):
        config.set('export_enable_fp16', not export_enable_fp16)
    
    imgui.separator()
    
    # CUDA settings
    imgui.text("CUDA Settings")
    
    use_cuda_graph = config.get('use_cuda_graph', False)
    if imgui.checkbox("Use CUDA Graph", use_cuda_graph):
        config.set('use_cuda_graph', not use_cuda_graph)
    
    use_pinned_memory = config.get('use_pinned_memory', True)
    if imgui.checkbox("Use Pinned Memory", use_pinned_memory):
        config.set('use_pinned_memory', not use_pinned_memory)