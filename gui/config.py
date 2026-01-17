"""
Configuration system for the PyImGui overlay
Handles loading, saving, and managing config.ini
"""
import configparser
import os
from typing import Dict, Any, Optional


class Config:
    def __init__(self, config_path: str = "config.ini"):
        self.config_path = config_path
        self.config = configparser.ConfigParser()
        self.config.optionxform = str  # Preserve case
        
        # Default values that match the C++ version
        self.defaults = {
            # Capture settings
            'capture_method': 'duplication_api',
            'detection_resolution': '320',
            'normal_fov_circle_size': '320',
            'ads_fov_circle_size': '320',
            'use_seperate_ads_fov': 'false',
            'capture_fps': '60',
            'capture_use_cuda': 'false',
            'monitor_idx': '0',
            'circle_mask': 'true',
            'show_custom_area': 'false',
            'custom_area_extra_width': '10',
            'export_masks': 'false',
            
            # Target settings
            'disable_headshot': 'false',
            'body_y_offset': '0.00',
            'head_y_offset': '0.00',
            'ignore_third_person': 'false',
            'shooting_range_targets': 'false',
            'auto_aim': 'false',
            
            # Mouse settings
            'aimbot_enabled': 'true',
            'dpi': '1000',
            'sensitivity': '1.00',
            'sensitivity_x': '1.00',
            'sensitivity_y': '1.00',
            'fovX': '100',
            'fovY': '129',
            'zoomFovX': '60',
            'zoomFovY': '91',
            'mouseSpeedRandomness': '0.00',
            'mouse_speed_profile': '5',
            'predictionInterval': '0.01',
            'prediction_futurePositions': '1',
            'draw_futurePositions': 'false',
            'easynorecoil': 'false',
            'easynorecoil_always_active': 'true',
            'easynorecoilstrength': '0.0',
            'input_method': 'WIN32',
            
            # Auto Pause System
            'auto_pause_enabled': 'true',
            'auto_pause_sensitivity': 'false',
            
            # Arduino settings
            'arduino_baudrate': '9600',
            'arduino_port': 'AUTO',
            'arduino_16_bit_mouse': 'false',
            'arduino_enable_keys': 'false',
            'virtual_hostshield': 'false',
            
            # Kmbox_B settings
            'kmbox_baudrate': '115200',
            'kmbox_port': 'AUTO',
            
            # Makcu settings
            'makcu_baudrate': '115200',
            'makcu_port': 'AUTO',
            
            # Mouse shooting
            'auto_shoot': 'false',
            'spam_click': 'false',
            'spam_cps': '15',
            'bScope_multiplier_x': '1.0',
            'bScope_multiplier_y': '1.0',
            'trigger_delay_ms': '0',
            
            # AI settings
            'backend': 'TRT',
            'dml_device_id': '0',
            'ai_model': 'Zelesis.engine',
            'confidence_threshold': '0.15',
            'nms_threshold': '0.50',
            'max_detections': '100',
            'postprocess': 'yolo12',
            'export_enable_fp8': 'false',
            'export_enable_fp16': 'true',
            
            # CUDA settings
            'use_cuda_graph': 'false',
            'use_pinned_memory': 'true',
            
            # Buttons
            'button_targeting': 'RMB',
            'button_shoot': 'LMB',
            'button_zoom': 'RMB',
            'button_exit': 'F3',
            'button_pause': 'F2',
            'button_reload_config': 'F4',
            'button_open_overlay': 'Ins',
            'enable_arrows_settings': 'false',
            
            # Presets
            'preset_hotkey_1': '',
            'preset_name_1': '',
            'preset_hotkey_2': '',
            'preset_name_2': '',
            'preset_hotkey_3': '',
            'preset_name_3': '',
            'preset_hotkey_4': '',
            'preset_name_4': '',
            'preset_hotkey_5': '',
            'preset_name_5': '',
            'preset_hotkey_6': '',
            'preset_name_6': '',
            'preset_hotkey_7': '',
            'preset_name_7': '',
            'preset_hotkey_8': '',
            'preset_name_8': '',
            'preset_hotkey_9': '',
            'preset_name_9': '',
            'preset_hotkey_10': '',
            'preset_name_10': '',
            
            # Overlay settings
            'ui_color_hue': '227',
            'ui_color_saturation': '184',
            'ui_color_brightness': '255',
            'show_boxes': 'true',
            'show_tracer_lines': 'true',
            'show_detection_window': 'true',
            'show_fps': 'true',
            'fps_top_left': 'true',
            'line_thickness': '2',
            'zelesis_stays_on_top': 'false',
            'box_style': '2',
            'show_target_highlight': 'true',
            'target_color_r': '245',
            'target_color_g': '66',
            'target_color_b': '66',
            'show_confidence': 'true',
            'show_crosshair': 'false',
            'crosshair_color_r': '255',
            'crosshair_color_g': '255',
            'crosshair_color_b': '255',
            'crosshair_length': '5',
            'crosshair_thickness': '2',
            'crosshair_spacing': '3',
            'overlay_opacity': '255',
            'box_color_r': '126',
            'box_color_g': '245',
            'box_color_b': '66',
            'tracer_color_r': '255',
            'tracer_color_g': '112',
            'tracer_color_b': '231',
            'detection_window_color_r': '255',
            'detection_window_color_g': '255',
            'detection_window_color_b': '255',
            
            # Custom Classes
            'class_player': '0',
            'class_bot': '1',
            'class_weapon': '2',
            'class_outline': '3',
            'class_dead_body': '4',
            'class_hideout_target_human': '5',
            'class_hideout_target_balls': '6',
            'class_head': '7',
            'class_smoke': '8',
            'class_fire': '9',
            'class_third_person': '10',
            
            # PID Control
            'use_pid': 'false',
            'proportional': '0.0500',
            'integral': '4.0000',
            'derivative': '0.0025',
            'advanced_mode': 'false',
            'use_unified_interface': 'true',
            
            # Visual Overlay State Persistence
            'previous_show_boxes': 'false',
            'previous_show_tracers': 'false',
            'previous_show_detection_window': 'false',
            'previous_show_fps': 'false',
            'previous_show_crosshair': 'false',
        }
        
        # Load or create config
        self.load()
    
    def load(self):
        """Load configuration from file, creating default if not exists"""
        if not os.path.exists(self.config_path):
            self._create_default_config()
        else:
            # The config.ini file is in a flat format without sections
            # We need to parse it manually
            self._parse_flat_config()
            # Convert flat format to sectioned format
            self._convert_flat_to_sections()
            # Ensure all default values exist
            self._ensure_all_defaults()
    
    def _create_default_config(self):
        """Create a default configuration file"""
        self.config['Capture'] = {}
        self.config['Target'] = {}
        self.config['Mouse move'] = {}
        self.config['Auto Pause System'] = {}
        self.config['Arduino'] = {}
        self.config['Kmbox_B'] = {}
        self.config['Makcu'] = {}
        self.config['Mouse shooting'] = {}
        self.config['AI'] = {}
        self.config['CUDA'] = {}
        self.config['Buttons'] = {}
        self.config['Overlay'] = {}
        self.config['Target Highlighting'] = {}
        self.config['Crosshair System'] = {}
        self.config['Visual Overlay Colors (RGB)'] = {}
        self.config['Custom Classes'] = {}
        self.config['PID Control'] = {}
        
        # Add all default values to appropriate sections
        for key, value in self.defaults.items():
            if key.startswith('capture_'):
                self.config['Capture'][key] = value
            elif key.startswith('disable_') or key.startswith('body_') or key.startswith('head_') or key.startswith('ignore_') or key.startswith('shooting_') or key.startswith('auto_aim'):
                self.config['Target'][key] = value
            elif key.startswith('aimbot_') or key.startswith('dpi') or key.startswith('sensitivity') or key.startswith('fov') or key.startswith('zoom') or key.startswith('mouse') or key.startswith('prediction') or key.startswith('draw_') or key.startswith('easy') or key.startswith('input_'):
                self.config['Mouse move'][key] = value
            elif key.startswith('auto_pause_'):
                self.config['Auto Pause System'][key] = value
            elif key.startswith('arduino_'):
                self.config['Arduino'][key] = value
            elif key.startswith('kmbox_'):
                self.config['Kmbox_B'][key] = value
            elif key.startswith('makcu_'):
                self.config['Makcu'][key] = value
            elif key.startswith('auto_shoot') or key.startswith('spam_') or key.startswith('bScope_') or key.startswith('trigger_'):
                self.config['Mouse shooting'][key] = value
            elif key.startswith('backend') or key.startswith('dml_') or key.startswith('ai_') or key.startswith('confidence') or key.startswith('nms') or key.startswith('max_') or key.startswith('postprocess') or key.startswith('export_'):
                self.config['AI'][key] = value
            elif key.startswith('use_cuda') or key.startswith('use_pinned'):
                self.config['CUDA'][key] = value
            elif key.startswith('button_') or key.startswith('enable_arrows'):
                self.config['Buttons'][key] = value
            elif key.startswith('preset_'):
                if 'Buttons' not in self.config:
                    self.config['Buttons'] = {}
                self.config['Buttons'][key] = value
            elif key.startswith('ui_color_') or key.startswith('show_') or key.startswith('line_') or key.startswith('zelesis_') or key.startswith('box_style'):
                self.config['Overlay'][key] = value
            elif key.startswith('target_color_') or key.startswith('show_confidence'):
                self.config['Target Highlighting'][key] = value
            elif key.startswith('crosshair_'):
                self.config['Crosshair System'][key] = value
            elif key.startswith('box_color_') or key.startswith('tracer_color_') or key.startswith('detection_window_color_'):
                self.config['Visual Overlay Colors (RGB)'][key] = value
            elif key.startswith('class_'):
                self.config['Custom Classes'][key] = value
            elif key.startswith('use_pid') or key.startswith('proportional') or key.startswith('integral') or key.startswith('derivative') or key.startswith('advanced_') or key.startswith('use_unified'):
                self.config['PID Control'][key] = value
            elif key.startswith('previous_'):
                if 'Overlay' not in self.config:
                    self.config['Overlay'] = {}
                self.config['Overlay'][key] = value
        
        self.save()
    
    def _ensure_all_defaults(self):
        """Ensure all default values exist in the config"""
        for key, value in self.defaults.items():
            found = False
            for section in self.config.sections():
                if key in self.config[section]:
                    found = True
                    break
            
            if not found:
                # Add to appropriate section
                if key.startswith('capture_'):
                    if 'Capture' not in self.config:
                        self.config['Capture'] = {}
                    self.config['Capture'][key] = value
                elif key.startswith('disable_') or key.startswith('body_') or key.startswith('head_') or key.startswith('ignore_') or key.startswith('shooting_') or key.startswith('auto_aim'):
                    if 'Target' not in self.config:
                        self.config['Target'] = {}
                    self.config['Target'][key] = value
                elif key.startswith('aimbot_') or key.startswith('dpi') or key.startswith('sensitivity') or key.startswith('fov') or key.startswith('zoom') or key.startswith('mouse') or key.startswith('prediction') or key.startswith('draw_') or key.startswith('easy') or key.startswith('input_'):
                    if 'Mouse move' not in self.config:
                        self.config['Mouse move'] = {}
                    self.config['Mouse move'][key] = value
                elif key.startswith('auto_pause_'):
                    if 'Auto Pause System' not in self.config:
                        self.config['Auto Pause System'] = {}
                    self.config['Auto Pause System'][key] = value
                elif key.startswith('arduino_'):
                    if 'Arduino' not in self.config:
                        self.config['Arduino'] = {}
                    self.config['Arduino'][key] = value
                elif key.startswith('kmbox_'):
                    if 'Kmbox_B' not in self.config:
                        self.config['Kmbox_B'] = {}
                    self.config['Kmbox_B'][key] = value
                elif key.startswith('makcu_'):
                    if 'Makcu' not in self.config:
                        self.config['Makcu'] = {}
                    self.config['Makcu'][key] = value
                elif key.startswith('auto_shoot') or key.startswith('spam_') or key.startswith('bScope_') or key.startswith('trigger_'):
                    if 'Mouse shooting' not in self.config:
                        self.config['Mouse shooting'] = {}
                    self.config['Mouse shooting'][key] = value
                elif key.startswith('backend') or key.startswith('dml_') or key.startswith('ai_') or key.startswith('confidence') or key.startswith('nms') or key.startswith('max_') or key.startswith('postprocess') or key.startswith('export_'):
                    if 'AI' not in self.config:
                        self.config['AI'] = {}
                    self.config['AI'][key] = value
                elif key.startswith('use_cuda') or key.startswith('use_pinned'):
                    if 'CUDA' not in self.config:
                        self.config['CUDA'] = {}
                    self.config['CUDA'][key] = value
                elif key.startswith('button_') or key.startswith('enable_arrows') or key.startswith('preset_'):
                    if 'Buttons' not in self.config:
                        self.config['Buttons'] = {}
                    self.config['Buttons'][key] = value
                elif key.startswith('ui_color_') or key.startswith('show_') or key.startswith('line_') or key.startswith('zelesis_') or key.startswith('box_style') or key.startswith('previous_'):
                    if 'Overlay' not in self.config:
                        self.config['Overlay'] = {}
                    self.config['Overlay'][key] = value
                elif key.startswith('target_color_') or key.startswith('show_confidence'):
                    if 'Target Highlighting' not in self.config:
                        self.config['Target Highlighting'] = {}
                    self.config['Target Highlighting'][key] = value
                elif key.startswith('crosshair_'):
                    if 'Crosshair System' not in self.config:
                        self.config['Crosshair System'] = {}
                    self.config['Crosshair System'][key] = value
                elif key.startswith('box_color_') or key.startswith('tracer_color_') or key.startswith('detection_window_color_'):
                    if 'Visual Overlay Colors (RGB)' not in self.config:
                        self.config['Visual Overlay Colors (RGB)'] = {}
                    self.config['Visual Overlay Colors (RGB)'][key] = value
                elif key.startswith('class_'):
                    if 'Custom Classes' not in self.config:
                        self.config['Custom Classes'] = {}
                    self.config['Custom Classes'][key] = value
                elif key.startswith('use_pid') or key.startswith('proportional') or key.startswith('integral') or key.startswith('derivative') or key.startswith('advanced_') or key.startswith('use_unified'):
                    if 'PID Control' not in self.config:
                        self.config['PID Control'] = {}
                    self.config['PID Control'][key] = value
    
    def save(self):
        """Save configuration to file"""
        with open(self.config_path, 'w') as f:
            self.config.write(f)
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value"""
        for section in self.config.sections():
            if key in self.config[section]:
                return self._convert_type(self.config[section][key])
        return default
    
    def set(self, key: str, value: Any):
        """Set a configuration value"""
        # Find the appropriate section for this key
        section = None
        for sec in self.config.sections():
            if key in self.config[sec]:
                section = sec
                break
        
        if section is None:
            # Determine section based on key prefix
            if key.startswith('capture_'):
                section = 'Capture'
            elif key.startswith('disable_') or key.startswith('body_') or key.startswith('head_') or key.startswith('ignore_') or key.startswith('shooting_') or key.startswith('auto_aim'):
                section = 'Target'
            elif key.startswith('aimbot_') or key.startswith('dpi') or key.startswith('sensitivity') or key.startswith('fov') or key.startswith('zoom') or key.startswith('mouse') or key.startswith('prediction') or key.startswith('draw_') or key.startswith('easy') or key.startswith('input_'):
                section = 'Mouse move'
            elif key.startswith('auto_pause_'):
                section = 'Auto Pause System'
            elif key.startswith('arduino_'):
                section = 'Arduino'
            elif key.startswith('kmbox_'):
                section = 'Kmbox_B'
            elif key.startswith('makcu_'):
                section = 'Makcu'
            elif key.startswith('auto_shoot') or key.startswith('spam_') or key.startswith('bScope_') or key.startswith('trigger_'):
                section = 'Mouse shooting'
            elif key.startswith('backend') or key.startswith('dml_') or key.startswith('ai_') or key.startswith('confidence') or key.startswith('nms') or key.startswith('max_') or key.startswith('postprocess') or key.startswith('export_'):
                section = 'AI'
            elif key.startswith('use_cuda') or key.startswith('use_pinned'):
                section = 'CUDA'
            elif key.startswith('button_') or key.startswith('enable_arrows') or key.startswith('preset_'):
                section = 'Buttons'
            elif key.startswith('ui_color_') or key.startswith('show_') or key.startswith('line_') or key.startswith('zelesis_') or key.startswith('box_style') or key.startswith('previous_'):
                section = 'Overlay'
            elif key.startswith('target_color_') or key.startswith('show_confidence'):
                section = 'Target Highlighting'
            elif key.startswith('crosshair_'):
                section = 'Crosshair System'
            elif key.startswith('box_color_') or key.startswith('tracer_color_') or key.startswith('detection_window_color_'):
                section = 'Visual Overlay Colors (RGB)'
            elif key.startswith('class_'):
                section = 'Custom Classes'
            elif key.startswith('use_pid') or key.startswith('proportional') or key.startswith('integral') or key.startswith('derivative') or key.startswith('advanced_') or key.startswith('use_unified'):
                section = 'PID Control'
            else:
                section = 'General'
        
        if section not in self.config:
            self.config[section] = {}
        
        self.config[section][key] = str(value)
        self.save()
    
    def _parse_flat_config(self):
        """Parse the flat config.ini format into sections"""
        # Create a default section for flat format
        self.config['DEFAULT'] = {}
        
        with open(self.config_path, 'r') as f:
            for line in f:
                line = line.strip()
                # Skip comments and empty lines
                if line.startswith('#') or not line:
                    continue
                
                # Parse key-value pairs
                if '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()
                    self.config['DEFAULT'][key] = value
    
    def _convert_flat_to_sections(self):
        """Convert flat config to sectioned config based on key prefixes"""
        if 'DEFAULT' not in self.config:
            return
        
        # Create sections based on key prefixes
        sections = {
            'Capture': [],
            'Target': [],
            'Mouse move': [],
            'Auto Pause System': [],
            'Arduino': [],
            'Kmbox_B': [],
            'Makcu': [],
            'Mouse shooting': [],
            'AI': [],
            'CUDA': [],
            'Buttons': [],
            'Overlay': [],
            'Target Highlighting': [],
            'Crosshair System': [],
            'Visual Overlay Colors (RGB)': [],
            'Custom Classes': [],
            'PID Control': []
        }
        
        # Map keys to sections
        for key in self.config['DEFAULT']:
            if key.startswith('capture_'):
                sections['Capture'].append(key)
            elif key.startswith('disable_') or key.startswith('body_') or key.startswith('head_') or key.startswith('ignore_') or key.startswith('shooting_') or key.startswith('auto_aim'):
                sections['Target'].append(key)
            elif key.startswith('aimbot_') or key.startswith('dpi') or key.startswith('sensitivity') or key.startswith('fov') or key.startswith('zoom') or key.startswith('mouse') or key.startswith('prediction') or key.startswith('draw_') or key.startswith('easy') or key.startswith('input_'):
                sections['Mouse move'].append(key)
            elif key.startswith('auto_pause_'):
                sections['Auto Pause System'].append(key)
            elif key.startswith('arduino_'):
                sections['Arduino'].append(key)
            elif key.startswith('kmbox_'):
                sections['Kmbox_B'].append(key)
            elif key.startswith('makcu_'):
                sections['Makcu'].append(key)
            elif key.startswith('auto_shoot') or key.startswith('spam_') or key.startswith('bScope_') or key.startswith('trigger_'):
                sections['Mouse shooting'].append(key)
            elif key.startswith('backend') or key.startswith('dml_') or key.startswith('ai_') or key.startswith('confidence') or key.startswith('nms') or key.startswith('max_') or key.startswith('postprocess') or key.startswith('export_'):
                sections['AI'].append(key)
            elif key.startswith('use_cuda') or key.startswith('use_pinned'):
                sections['CUDA'].append(key)
            elif key.startswith('button_') or key.startswith('enable_arrows') or key.startswith('preset_'):
                sections['Buttons'].append(key)
            elif key.startswith('ui_color_') or key.startswith('show_') or key.startswith('line_') or key.startswith('zelesis_') or key.startswith('box_style') or key.startswith('previous_'):
                sections['Overlay'].append(key)
            elif key.startswith('target_color_') or key.startswith('show_confidence'):
                sections['Target Highlighting'].append(key)
            elif key.startswith('crosshair_'):
                sections['Crosshair System'].append(key)
            elif key.startswith('box_color_') or key.startswith('tracer_color_') or key.startswith('detection_window_color_'):
                sections['Visual Overlay Colors (RGB)'].append(key)
            elif key.startswith('class_'):
                sections['Custom Classes'].append(key)
            elif key.startswith('use_pid') or key.startswith('proportional') or key.startswith('integral') or key.startswith('derivative') or key.startswith('advanced_') or key.startswith('use_unified'):
                sections['PID Control'].append(key)
        
        # Create sections and move keys
        for section_name, keys in sections.items():
            if keys:  # Only create section if it has keys
                self.config[section_name] = {}
                for key in keys:
                    if key in self.config['DEFAULT']:
                        self.config[section_name][key] = self.config['DEFAULT'][key]
        
        # Clear the DEFAULT section instead of deleting it
        self.config['DEFAULT'].clear()
    
    def _convert_type(self, value: str) -> Any:
        """Convert string value to appropriate type"""
        if value.lower() in ('true', 'false'):
            return value.lower() == 'true'
        try:
            return int(value)
        except ValueError:
            try:
                return float(value)
            except ValueError:
                return value
    
    def reload(self):
        """Reload configuration from file"""
        self.config = configparser.ConfigParser()
        self.config.optionxform = str
        self.load()