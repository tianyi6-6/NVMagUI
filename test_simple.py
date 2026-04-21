#!/usr/bin/env python3
# Simple test for qtpynodeeditor library

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout
import qtpynodeeditor as nodeeditor
from qtpynodeeditor import FlowScene, FlowView, DataModelRegistry
from qtpynodeeditor.node_data import NodeData, NodeDataModel, NodeDataType

# Create a simple node model
class SimpleNode(NodeDataModel):
    name = "Simple Node"
    num_ports = {
        'input': 1,
        'output': 1,
    }
    data_type = NodeDataType("simple", "Simple")
    
    def __init__(self, style=None, parent=None):
        super().__init__(parent=parent)
        self._data = None
    
    def set_in_data(self, data, port):
        self._data = data
        self.data_updated.emit(0)
    
    def out_data(self, port):
        return self._data

# Create a simple data type
class SimpleData(NodeData):
    data_type = NodeDataType("simple", "Simple")
    
    def __init__(self, value=None):
        super().__init__()
        self.value = value

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Node Editor Test")
        self.setGeometry(100, 100, 800, 600)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create layout
        layout = QVBoxLayout(central_widget)
        
        # Create registry and register node type
        registry = DataModelRegistry()
        registry.register_model(SimpleNode, category="Test")
        
        # Create scene
        scene = FlowScene(registry=registry)
        
        # Create view
        view = FlowView(scene)
        layout.addWidget(view)
        
        # Create nodes
        node1 = scene.create_node(SimpleNode)
        node2 = scene.create_node(SimpleNode)
        
        # Position nodes
        if node1:
            node1.set_pos(100, 100)
        if node2:
            node2.set_pos(300, 100)
        
        # Connect nodes
        if node1 and node2:
            scene.create_connection(
                node1[nodeeditor.PortType.output][0],
                node2[nodeeditor.PortType.input][0]
            )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
