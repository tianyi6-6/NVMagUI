#!/usr/bin/env python3
# Theme manager for NVMagUI refactoring

from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QColor, QPalette
from PySide6.QtCore import Qt

class ThemeManager:
    """Theme manager for NVMagUI node editor"""
    
    def __init__(self):
        """Initialize theme manager"""
        self.current_theme = "dark"
        self.themes = {
            "dark": self._create_dark_theme(),
            "light": self._create_light_theme()
        }
    
    def _create_dark_theme(self):
        """Create dark theme"""
        return {
            "background": QColor(40, 40, 40),
            "foreground": QColor(200, 200, 200),
            "node_background": QColor(60, 60, 60),
            "node_border": QColor(100, 100, 100),
            "node_title": QColor(255, 255, 255),
            "port_input": QColor(100, 100, 255),
            "port_output": QColor(255, 100, 100),
            "connection": QColor(150, 150, 150),
            "text": QColor(200, 200, 200),
            "highlight": QColor(255, 255, 0),
            "error": QColor(255, 100, 100),
            "success": QColor(100, 255, 100)
        }
    
    def _create_light_theme(self):
        """Create light theme"""
        return {
            "background": QColor(240, 240, 240),
            "foreground": QColor(50, 50, 50),
            "node_background": QColor(220, 220, 220),
            "node_border": QColor(150, 150, 150),
            "node_title": QColor(0, 0, 0),
            "port_input": QColor(0, 0, 255),
            "port_output": QColor(255, 0, 0),
            "connection": QColor(100, 100, 100),
            "text": QColor(50, 50, 50),
            "highlight": QColor(255, 215, 0),
            "error": QColor(255, 0, 0),
            "success": QColor(0, 255, 0)
        }
    
    def set_theme(self, theme_name):
        """Set current theme"""
        if theme_name in self.themes:
            self.current_theme = theme_name
            self.apply_theme()
    
    def apply_theme(self):
        """Apply current theme to application"""
        theme = self.themes[self.current_theme]
        app = QApplication.instance()
        if app:
            palette = QPalette()
            palette.setColor(QPalette.Window, theme["background"])
            palette.setColor(QPalette.WindowText, theme["foreground"])
            palette.setColor(QPalette.Base, theme["background"])
            palette.setColor(QPalette.AlternateBase, theme["node_background"])
            palette.setColor(QPalette.Text, theme["text"])
            palette.setColor(QPalette.Button, theme["node_background"])
            palette.setColor(QPalette.ButtonText, theme["text"])
            palette.setColor(QPalette.Highlight, theme["highlight"])
            palette.setColor(QPalette.HighlightedText, theme["background"])
            app.setPalette(palette)
    
    def get_theme(self):
        """Get current theme"""
        return self.themes[self.current_theme]
    
    def get_theme_names(self):
        """Get all theme names"""
        return list(self.themes.keys())
