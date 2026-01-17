"""
Main PyImGui overlay window and render loop
"""
import glfw
import imgui
from imgui.integrations.glfw import GlfwRenderer
import OpenGL.GL as gl
from typing import Optional
import threading
import time
from .config import Config
from .draw_buttons import draw_buttons
from .draw_capture import draw_capture
from .draw_ai import draw_ai


class OverlayGUI:
    def __init__(self):
        self.config = Config()
        self.window = None
        self.renderer = None
        self.should_close = False
        self.is_running = False
        self.thread = None
        
        # Window properties
        self.width = 720
        self.height = 500
        self.min_width = 420
        self.min_height = 300
        self.drag_height = 30
        self.is_dragging = False
        self.drag_offset = (0, 0)
        self.window_pos = (100, 100)
        
        # Performance tracking
        self.last_frame_time = 0
        self.fps = 0
        self.frame_count = 0
        self.last_fps_time = 0
    
    def initialize(self):
        """Initialize GLFW and ImGui"""
        if not glfw.init():
            raise RuntimeError("Failed to initialize GLFW")
        
        # Create a hidden window first to get OpenGL context
        glfw.window_hint(glfw.VISIBLE, glfw.FALSE)
        glfw.window_hint(glfw.DECORATED, glfw.FALSE)
        glfw.window_hint(glfw.TRANSPARENT_FRAMEBUFFER, glfw.TRUE)
        glfw.window_hint(glfw.FLOATING, glfw.TRUE)
        glfw.window_hint(glfw.RESIZABLE, glfw.TRUE)
        
        self.window = glfw.create_window(self.width, self.height, "Zelesis AI Overlay", None, None)
        if not self.window:
            glfw.terminate()
            raise RuntimeError("Failed to create GLFW window")
        
        glfw.make_context_current(self.window)
        glfw.set_window_pos(self.window, *self.window_pos)
        glfw.set_window_size_limits(self.window, self.min_width, self.min_height, glfw.DONT_CARE, glfw.DONT_CARE)
        
        # Set up ImGui
        imgui.create_context()
        self.renderer = GlfwRenderer(self.window)
        
        # Set window to be transparent and undecorated
        glfw.set_window_attrib(self.window, glfw.DECORATED, glfw.FALSE)
        
        # Set up callbacks
        glfw.set_window_size_callback(self.window, self._window_size_callback)
        glfw.set_cursor_pos_callback(self.window, self._cursor_pos_callback)
        glfw.set_mouse_button_callback(self.window, self._mouse_button_callback)
        
        # Make window visible
        glfw.show_window(self.window)
        
        # Set up OpenGL for transparency
        gl.glEnable(gl.GL_BLEND)
        gl.glBlendFunc(gl.GL_SRC_ALPHA, gl.GL_ONE_MINUS_SRC_ALPHA)
    
    def _window_size_callback(self, window, width, height):
        """Handle window resize"""
        self.width = width
        self.height = height
    
    def _cursor_pos_callback(self, window, xpos, ypos):
        """Handle mouse movement for dragging"""
        if self.is_dragging:
            # Calculate new window position
            new_x = xpos - self.drag_offset[0]
            new_y = ypos - self.drag_offset[1]
            glfw.set_window_pos(window, new_x, new_y)
            self.window_pos = (new_x, new_y)
    
    def _mouse_button_callback(self, window, button, action, mods):
        """Handle mouse button events"""
        if button == glfw.MOUSE_BUTTON_LEFT and action == glfw.PRESS:
            # Check if click is in drag area (top 30px)
            xpos, ypos = glfw.get_cursor_pos(window)
            if ypos <= self.drag_height:
                self.is_dragging = True
                self.drag_offset = (xpos, ypos)
                # Get current window position
                self.window_pos = glfw.get_window_pos(window)
        elif button == glfw.MOUSE_BUTTON_LEFT and action == glfw.RELEASE:
            self.is_dragging = False
    
    def _handle_hotkeys(self):
        """Handle global hotkeys"""
        # Check for F2 (pause)
        if glfw.get_key(self.window, glfw.KEY_F2) == glfw.PRESS:
            print("F2 pressed - Pause functionality")
        
        # Check for F3 (exit)
        if glfw.get_key(self.window, glfw.KEY_F3) == glfw.PRESS:
            self.should_close = True
        
        # Check for F4 (reload config)
        if glfw.get_key(self.window, glfw.KEY_F4) == glfw.PRESS:
            print("F4 pressed - Reloading config")
            self.config.reload()
        
        # Check for Insert (open overlay) - this is handled by the main app
        if glfw.get_key(self.window, glfw.KEY_INSERT) == glfw.PRESS:
            print("Insert pressed - Open overlay")
    
    def _update_fps(self):
        """Update FPS counter"""
        current_time = time.time()
        self.frame_count += 1
        
        if current_time - self.last_fps_time >= 1.0:
            self.fps = self.frame_count
            self.frame_count = 0
            self.last_fps_time = current_time
    
    def render_frame(self):
        """Render a single frame"""
        glfw.poll_events()
        self._handle_hotkeys()
        
        # Start ImGui frame
        self.renderer.process_inputs()
        imgui.new_frame()
        
        # Set up window
        imgui.set_next_window_position(0, 0)
        imgui.set_next_window_size(self.width, self.height)
        
        # Main window flags
        window_flags = (
            imgui.WINDOW_NO_TITLE_BAR |
            imgui.WINDOW_NO_RESIZE |
            imgui.WINDOW_NO_MOVE |
            imgui.WINDOW_NO_COLLAPSE |
            imgui.WINDOW_NO_SCROLLBAR
        )
        
        # Begin main window
        imgui.begin("Overlay", flags=window_flags)
        
        # Draw drag bar at top
        imgui.push_style_color(imgui.COLOR_BUTTON, 0.2, 0.2, 0.2, 1.0)
        imgui.button("##dragbar", self.width, self.drag_height)
        imgui.pop_style_color()
        
        # Add some spacing
        imgui.dummy(0, 5)
        
        # Create tabs for different sections
        if imgui.begin_tab_bar("SettingsTabs"):
            
            # Buttons tab
            if imgui.begin_tab_item("Buttons"):
                draw_buttons(self.config)
                imgui.end_tab_item()
            
            # Capture tab
            if imgui.begin_tab_item("Capture"):
                draw_capture(self.config)
                imgui.end_tab_item()
            
            # AI tab
            if imgui.begin_tab_item("AI"):
                draw_ai(self.config)
                imgui.end_tab_item()
            
            # Mouse tab (placeholder for now)
            if imgui.begin_tab_item("Mouse"):
                imgui.text("Mouse settings will be implemented")
                imgui.end_tab_item()
            
            # Depth tab (placeholder for now)
            if imgui.begin_tab_item("Depth"):
                imgui.text("Depth settings will be implemented")
                imgui.end_tab_item()
            
            # Game Overlay tab (placeholder for now)
            if imgui.begin_tab_item("Game Overlay"):
                imgui.text("Game overlay settings will be implemented")
                imgui.end_tab_item()
            
            # Debug tab (placeholder for now)
            if imgui.begin_tab_item("Debug"):
                imgui.text("Debug settings will be implemented")
                imgui.end_tab_item()
            
            # Stats tab (placeholder for now)
            if imgui.begin_tab_item("Stats"):
                imgui.text("Stats will be displayed here")
                imgui.text(f"FPS: {self.fps}")
                imgui.end_tab_item()
            
            imgui.end_tab_bar()
        
        imgui.end()
        
        # Render
        gl.glClearColor(0, 0, 0, 0)
        gl.glClear(gl.GL_COLOR_BUFFER_BIT)
        imgui.render()
        self.renderer.render(imgui.get_draw_data())
        glfw.swap_buffers(self.window)
        
        self._update_fps()
    
    def run(self):
        """Main render loop"""
        self.is_running = True
        self.should_close = False
        
        try:
            while not glfw.window_should_close(self.window) and not self.should_close:
                self.render_frame()
                time.sleep(0.01)  # Small delay to prevent CPU overload
        finally:
            self.cleanup()
            self.is_running = False
    
    def start_thread(self):
        """Start the overlay in a separate thread"""
        if self.thread and self.thread.is_alive():
            return
        
        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()
    
    def stop(self):
        """Stop the overlay"""
        self.should_close = True
        if self.thread:
            self.thread.join(timeout=5)
    
    def cleanup(self):
        """Clean up resources"""
        if self.renderer:
            self.renderer.shutdown()
        imgui.destroy_context()
        if self.window:
            glfw.destroy_window(self.window)
        glfw.terminate()
    
    def is_alive(self) -> bool:
        """Check if overlay is running"""
        return self.is_running and (self.thread is None or self.thread.is_alive())


def create_overlay() -> OverlayGUI:
    """Factory function to create overlay instance"""
    overlay = OverlayGUI()
    overlay.initialize()
    return overlay