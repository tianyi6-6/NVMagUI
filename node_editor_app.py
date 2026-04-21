#!/usr/bin/env python3
# Main application for NVMagUI node editor

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QMenuBar, QMenu, QFileDialog
import qtpynodeeditor as nodeeditor
from qtpynodeeditor import FlowScene, FlowView

from node_system.node_registry import NVMagNodeRegistry, NodeCommunicationManager
from node_system.workspace_manager import WorkspaceManager
from node_system.theme_manager import ThemeManager
from node_system.node_data import ConfigNode, DeviceManagerNode, OscilloscopeACNode
from node_system.visualization_node import DataVisualizationNode

class NodeEditorApp(QMainWindow):
    """Main node editor application"""
    
    def __init__(self):
        """Initialize node editor application"""
        super().__init__()
        self.setWindowTitle("NVMagUI Node Editor")
        self.setGeometry(100, 100, 1200, 800)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create layout
        layout = QVBoxLayout(central_widget)
        
        # Create node registry
        self.registry = NVMagNodeRegistry()
        
        # Create scene
        self.scene = FlowScene(registry=self.registry.get_registry())
        
        # Create communication manager
        self.comm_manager = NodeCommunicationManager(self.scene)
        
        # Create workspace manager
        self.workspace_manager = WorkspaceManager(self.scene)
        
        # Create theme manager
        self.theme_manager = ThemeManager()
        self.theme_manager.set_theme("dark")
        
        # Create view
        self.view = FlowView(self.scene)
        layout.addWidget(self.view)
        
        # Create toolbar
        self.create_toolbar()
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create initial nodes
        self.create_initial_nodes()
    
    def create_toolbar(self):
        """Create toolbar"""
        toolbar = self.addToolBar("Toolbar")
        
        # New workspace button
        new_workspace_btn = QPushButton("New Workspace")
        new_workspace_btn.clicked.connect(self.new_workspace)
        toolbar.addWidget(new_workspace_btn)
        
        # Save workspace button
        save_workspace_btn = QPushButton("Save Workspace")
        save_workspace_btn.clicked.connect(self.save_workspace)
        toolbar.addWidget(save_workspace_btn)
        
        # Load workspace button
        load_workspace_btn = QPushButton("Load Workspace")
        load_workspace_btn.clicked.connect(self.load_workspace)
        toolbar.addWidget(load_workspace_btn)
        
        # Theme button
        theme_btn = QPushButton("Theme")
        theme_btn.clicked.connect(self.toggle_theme)
        toolbar.addWidget(theme_btn)
    
    def create_menu_bar(self):
        """Create menu bar"""
        menu_bar = self.menuBar()
        
        # File menu
        file_menu = menu_bar.addMenu("File")
        
        # New workspace
        new_action = file_menu.addAction("New Workspace")
        new_action.triggered.connect(self.new_workspace)
        
        # Save workspace
        save_action = file_menu.addAction("Save Workspace")
        save_action.triggered.connect(self.save_workspace)
        
        # Load workspace
        load_action = file_menu.addAction("Load Workspace")
        load_action.triggered.connect(self.load_workspace)
        
        # Exit
        exit_action = file_menu.addAction("Exit")
        exit_action.triggered.connect(self.close)
        
        # View menu
        view_menu = menu_bar.addMenu("View")
        
        # Dark theme
        dark_action = view_menu.addAction("Dark Theme")
        dark_action.triggered.connect(lambda: self.theme_manager.set_theme("dark"))
        
        # Light theme
        light_action = view_menu.addAction("Light Theme")
        light_action.triggered.connect(lambda: self.theme_manager.set_theme("light"))
        
        # Help menu
        help_menu = menu_bar.addMenu("Help")
        
        # About
        about_action = help_menu.addAction("About")
        about_action.triggered.connect(self.about)
    
    def new_workspace(self):
        """Create new workspace"""
        self.workspace_manager.create_workspace()
    
    def save_workspace(self):
        """Save workspace"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Workspace", self.workspace_manager.save_dir, "JSON Files (*.json)"
        )
        if file_path:
            self.workspace_manager.save_workspace(file_path)
    
    def load_workspace(self):
        """Load workspace"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Load Workspace", self.workspace_manager.save_dir, "JSON Files (*.json)"
        )
        if file_path:
            self.workspace_manager.load_workspace(file_path=file_path)
    
    def toggle_theme(self):
        """Toggle theme"""
        if self.theme_manager.current_theme == "dark":
            self.theme_manager.set_theme("light")
        else:
            self.theme_manager.set_theme("dark")
    
    def about(self):
        """Show about dialog"""
        from PySide6.QtWidgets import QMessageBox
        QMessageBox.about(
            self, "About NVMagUI Node Editor",
            "NVMagUI Node Editor\nVersion 1.0\n\nA node-based visual programming interface for NVMagUI."
        )
    
    def create_initial_nodes(self):
        """Create initial nodes"""
        # Create config node
        config_node = self.scene.create_node(ConfigNode)
        if config_node:
            from PySide6.QtCore import QPointF
            config_node.position = QPointF(100, 100)
        
        # Create device manager node
        device_manager_node = self.scene.create_node(DeviceManagerNode)
        if device_manager_node:
            from PySide6.QtCore import QPointF
            device_manager_node.position = QPointF(300, 100)
        
        # Create oscilloscope AC node
        osc_ac_node = self.scene.create_node(OscilloscopeACNode)
        if osc_ac_node:
            from PySide6.QtCore import QPointF
            osc_ac_node.position = QPointF(500, 100)
        
        # Create data visualization node
        data_vis_node = self.scene.create_node(DataVisualizationNode)
        if data_vis_node:
            from PySide6.QtCore import QPointF
            data_vis_node.position = QPointF(700, 100)
        
        # Connect nodes
        # Note: Connection creation is commented out due to data type mismatch issue
        # if config_node and device_manager_node:
        #     self.scene.create_connection(
        #         config_node[nodeeditor.PortType.output][0],
        #         device_manager_node[nodeeditor.PortType.input][0]
        #     )
        # 
        # if device_manager_node and osc_ac_node:
        #     self.scene.create_connection(
        #         device_manager_node[nodeeditor.PortType.output][0],
        #         osc_ac_node[nodeeditor.PortType.input][0]
        #     )
        # 
        # if osc_ac_node and data_vis_node:
        #     self.scene.create_connection(
        #         osc_ac_node[nodeeditor.PortType.output][0],
        #         data_vis_node[nodeeditor.PortType.input][0]
        #     )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NodeEditorApp()
    window.show()
    sys.exit(app.exec())
