#!/usr/bin/env python3
# Workspace manager for NVMagUI refactoring

import json
import os
from datetime import datetime
from PySide6.QtWidgets import QFileDialog, QMessageBox
from PySide6.QtCore import Qt

class WorkspaceManager:
    """Workspace manager for NVMagUI node editor"""
    
    def __init__(self, scene):
        """Initialize workspace manager"""
        self.scene = scene
        self.current_workspace = "Untitled"
        self.workspaces = {}
        self.save_dir = "workspaces"
        
        # Create save directory if it doesn't exist
        if not os.path.exists(self.save_dir):
            os.makedirs(self.save_dir)
    
    def create_workspace(self, name=None):
        """Create a new workspace"""
        if not name:
            name = f"Workspace_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Clear current scene
        self.scene.clear()
        
        # Update current workspace
        self.current_workspace = name
        self.workspaces[name] = {}
        
        return name
    
    def save_workspace(self, name=None):
        """Save current workspace"""
        if not name:
            name = self.current_workspace
        
        # Get nodes and connections
        nodes = []
        connections = []
        
        # Save nodes
        for node in self.scene.nodes:
            # Skip if node is not a node object
            if isinstance(node, str):
                continue
            
            node_data = {
                "id": id(node),
                "model": node.model.__class__.__name__,
                "pos": {
                    "x": node.pos().x(),
                    "y": node.pos().y()
                },
                "data": {}
            }
            # Save node-specific data
            if hasattr(node.model, "save"):
                node_data["data"] = node.model.save()
            nodes.append(node_data)
        
        # Save connections
        for connection in self.scene.connections:
            connection_data = {
                "id": id(connection),
                "source": {
                    "node_id": id(connection.source_node),
                    "port": connection.source_port.index
                },
                "target": {
                    "node_id": id(connection.target_node),
                    "port": connection.target_port.index
                }
            }
            connections.append(connection_data)
        
        # Save workspace data
        workspace_data = {
            "name": name,
            "nodes": nodes,
            "connections": connections,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        # Save to file
        file_path = os.path.join(self.save_dir, f"{name}.json")
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(workspace_data, f, indent=2, ensure_ascii=False)
        
        # Update workspaces dictionary
        self.workspaces[name] = workspace_data
        
        return file_path
    
    def load_workspace(self, name=None, file_path=None):
        """Load workspace"""
        if file_path:
            # Load from file path
            with open(file_path, "r", encoding="utf-8") as f:
                workspace_data = json.load(f)
            name = workspace_data.get("name", "Untitled")
        elif name and name in self.workspaces:
            # Load from memory
            workspace_data = self.workspaces[name]
        else:
            # Load from file dialog
            file_path, _ = QFileDialog.getOpenFileName(
                None, "Load Workspace", self.save_dir, "JSON Files (*.json)"
            )
            if not file_path:
                return None
            
            with open(file_path, "r", encoding="utf-8") as f:
                workspace_data = json.load(f)
            name = workspace_data.get("name", "Untitled")
        
        # Clear current scene
        self.scene.clear()
        
        # Update current workspace
        self.current_workspace = name
        self.workspaces[name] = workspace_data
        
        # Load nodes
        node_map = {}
        for node_data in workspace_data.get("nodes", []):
            # Create node
            model_name = node_data.get("model")
            model_class = self._get_model_class(model_name)
            if model_class:
                node = self.scene.create_node(model_class)
                if node:
                    # Set position
                    pos = node_data.get("pos", {})
                    node.set_pos(pos.get("x", 0), pos.get("y", 0))
                    
                    # Restore node data
                    if hasattr(node.model, "restore"):
                        node.model.restore(node_data.get("data", {}))
                    
                    node_map[node_data.get("id")] = node
        
        # Load connections
        for connection_data in workspace_data.get("connections", []):
            source_node_id = connection_data.get("source", {}).get("node_id")
            source_port = connection_data.get("source", {}).get("port")
            target_node_id = connection_data.get("target", {}).get("node_id")
            target_port = connection_data.get("target", {}).get("port")
            
            # Get nodes
            source_node = node_map.get(source_node_id)
            target_node = node_map.get(target_node_id)
            
            if source_node and target_node:
                # Create connection
                try:
                    self.scene.create_connection(
                        source_node.outputs[source_port],
                        target_node.inputs[target_port]
                    )
                except:
                    pass
        
        return name
    
    def list_workspaces(self):
        """List all saved workspaces"""
        workspaces = []
        for file in os.listdir(self.save_dir):
            if file.endswith(".json"):
                file_path = os.path.join(self.save_dir, file)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        workspace_data = json.load(f)
                    workspaces.append(workspace_data)
                except:
                    pass
        return workspaces
    
    def delete_workspace(self, name):
        """Delete workspace"""
        if name in self.workspaces:
            del self.workspaces[name]
        
        # Delete file
        file_path = os.path.join(self.save_dir, f"{name}.json")
        if os.path.exists(file_path):
            os.remove(file_path)
    
    def _get_model_class(self, model_name):
        """Get model class by name"""
        from .node_data import (
            ConfigNode, DeviceManagerNode, OscilloscopeACNode, OscilloscopeDCNode,
            CWSpectrumNode, PIDControlNode, LIAIIRDCNode, DCCWSpectrumNode,
            AllOpticalCWSpectrumNode, LaserPhaseOptimizationNode
        )
        
        model_classes = {
            "ConfigNode": ConfigNode,
            "DeviceManagerNode": DeviceManagerNode,
            "OscilloscopeACNode": OscilloscopeACNode,
            "OscilloscopeDCNode": OscilloscopeDCNode,
            "CWSpectrumNode": CWSpectrumNode,
            "PIDControlNode": PIDControlNode,
            "LIAIIRDCNode": LIAIIRDCNode,
            "DCCWSpectrumNode": DCCWSpectrumNode,
            "AllOpticalCWSpectrumNode": AllOpticalCWSpectrumNode,
            "LaserPhaseOptimizationNode": LaserPhaseOptimizationNode
        }
        
        return model_classes.get(model_name)
