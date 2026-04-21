#!/usr/bin/env python3
# Node registry and communication mechanism for NVMagUI refactoring

import qtpynodeeditor as nodeeditor
from qtpynodeeditor import DataModelRegistry
from .node_data import (
    DeviceManagerNode, OscilloscopeACNode, OscilloscopeDCNode,
    CWSpectrumNode, PIDControlNode, ConfigNode, LIAIIRDCNode,
    DCCWSpectrumNode, AllOpticalCWSpectrumNode, LaserPhaseOptimizationNode
)
from .visualization_node import DataVisualizationNode, SpectrumVisualizationNode

class NVMagNodeRegistry:
    """Node registry for NVMagUI"""
    
    def __init__(self):
        self.registry = DataModelRegistry()
        self._register_nodes()
    
    def _register_nodes(self):
        """Register all node types"""
        # Config nodes
        self.registry.register_model(
            ConfigNode, 
            category='Config'
        )
        
        # Device management nodes
        self.registry.register_model(
            DeviceManagerNode, 
            category='Device Management'
        )
        
        # Oscilloscope nodes
        self.registry.register_model(
            OscilloscopeACNode, 
            category='Oscilloscope'
        )
        self.registry.register_model(
            OscilloscopeDCNode, 
            category='Oscilloscope'
        )
        
        # Spectrum nodes
        self.registry.register_model(
            CWSpectrumNode, 
            category='Spectrum'
        )
        
        # Control nodes
        self.registry.register_model(
            PIDControlNode, 
            category='Control'
        )
        
        # LIA nodes
        self.registry.register_model(
            LIAIIRDCNode, 
            category='LIA'
        )
        
        # CW spectrum nodes
        self.registry.register_model(
            DCCWSpectrumNode, 
            category='Spectrum'
        )
        self.registry.register_model(
            AllOpticalCWSpectrumNode, 
            category='Spectrum'
        )
        
        # Laser nodes
        self.registry.register_model(
            LaserPhaseOptimizationNode, 
            category='Laser'
        )
        
        # Visualization nodes
        self.registry.register_model(
            DataVisualizationNode, 
            category='Visualization'
        )
        self.registry.register_model(
            SpectrumVisualizationNode, 
            category='Visualization'
        )
    
    def get_registry(self):
        """Get the data model registry"""
        return self.registry
    
    def get_node_categories(self):
        """Get all node categories"""
        return self.registry.categories
    
    def get_nodes_by_category(self, category):
        """Get nodes by category"""
        return self.registry.models_by_category.get(category, [])

class NodeCommunicationManager:
    """Node communication manager"""
    
    def __init__(self, scene):
        self.scene = scene
        self._connections = {}
        self._setup_connections()
    
    def _setup_connections(self):
        """Setup signal connections"""
        # Connect to scene signals
        self.scene.connection_created.connect(self.on_connection_created)
        self.scene.connection_deleted.connect(self.on_connection_deleted)
    
    def on_connection_created(self, connection):
        """Handle connection created event"""
        source_node = connection.source_node
        target_node = connection.target_node
        
        # Store connection information
        if source_node not in self._connections:
            self._connections[source_node] = []
        self._connections[source_node].append(connection)
        
        # Notify nodes about connection
        if hasattr(source_node.model, 'output_connection_created'):
            source_node.model.output_connection_created(connection)
        if hasattr(target_node.model, 'input_connection_created'):
            target_node.model.input_connection_created(connection)
    
    def on_connection_deleted(self, connection):
        """Handle connection deleted event"""
        source_node = connection.source_node
        target_node = connection.target_node
        
        # Remove connection information
        if source_node in self._connections:
            self._connections[source_node].remove(connection)
            if not self._connections[source_node]:
                del self._connections[source_node]
        
        # Notify nodes about disconnection
        if hasattr(source_node.model, 'output_connection_deleted'):
            source_node.model.output_connection_deleted(connection)
        if hasattr(target_node.model, 'input_connection_deleted'):
            target_node.model.input_connection_deleted(connection)
    
    def get_connections(self, node):
        """Get all connections for a node"""
        return self._connections.get(node, [])
    
    def get_input_connections(self, node):
        """Get input connections for a node"""
        input_connections = []
        for source, connections in self._connections.items():
            for connection in connections:
                if connection.target_node == node:
                    input_connections.append(connection)
        return input_connections
    
    def get_output_connections(self, node):
        """Get output connections for a node"""
        return self._connections.get(node, [])
