#!/usr/bin/env python3
# Test script for qtpynodeeditor library

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QLineEdit
import qtpynodeeditor as nodeeditor
from qtpynodeeditor import (NodeData, NodeDataModel, NodeDataType, 
                            NodeValidationState, Port, PortType, 
                            DataModelRegistry, FlowScene, FlowView)

class IntegerData(NodeData):
    """Integer data type for nodes"""
    data_type = NodeDataType("integer", "Integer")
    
    def __init__(self, value: int = 0):
        super().__init__()
        self._value = value
    
    @property
    def value(self):
        return self._value
    
    def __str__(self):
        return f"{self._value}"

class AddModel(NodeDataModel):
    """Addition node model"""
    name = "Add"
    caption_visible = True
    num_ports = {
        PortType.input: 2,
        PortType.output: 1,
    }
    port_caption_visible = True
    data_type = {
        PortType.input: {0: IntegerData.data_type, 1: IntegerData.data_type},
        PortType.output: {0: IntegerData.data_type}
    }
    
    def __init__(self, style=None, parent=None):
        super().__init__(parent=parent)
        self._number1 = None
        self._number2 = None
        self._result = None
        self._validation_state = NodeValidationState.warning
        self._validation_message = 'Uninitialized'
    
    def _check_inputs(self):
        number1_ok = (self._number1 is not None)
        number2_ok = (self._number2 is not None)
        
        if not number1_ok or not number2_ok:
            self._validation_state = NodeValidationState.warning
            self._validation_message = "Missing inputs"
            self._result = None
            self.data_updated.emit(0)
            return False
        
        self._validation_state = NodeValidationState.valid
        self._validation_message = ''
        return True
    
    def out_data(self, port: int) -> NodeData:
        return self._result
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.index == 0:
            self._number1 = data
        elif port.index == 1:
            self._number2 = data
        
        if self._check_inputs():
            self.compute()
    
    def validation_state(self) -> NodeValidationState:
        return self._validation_state
    
    def validation_message(self) -> str:
        return self._validation_message
    
    def compute(self):
        if self._number1 and self._number2:
            self._result = IntegerData(self._number1.value + self._number2.value)
            self.data_updated.emit(0)

class NumberSourceModel(NodeDataModel):
    """Number input node model"""
    name = "NumberSource"
    caption_visible = False
    num_ports = {
        PortType.input: 0,
        PortType.output: 1,
    }
    port_caption = {
        PortType.output: {0: 'Value'}
    }
    data_type = {
        PortType.input: {},
        PortType.output: {0: IntegerData.data_type}
    }
    
    def __init__(self, style=None, parent=None):
        super().__init__(parent=parent)
        self._value = 0
        self._line_edit = QLineEdit()
        self._line_edit.setText(str(self._value))
        self._line_edit.textChanged.connect(self.on_text_edited)
    
    def out_data(self, port: int) -> NodeData:
        return IntegerData(self._value)
    
    def embedded_widget(self) -> QWidget:
        return self._line_edit
    
    def on_text_edited(self, text: str):
        try:
            self._value = int(text)
            self.data_updated.emit(0)
        except ValueError:
            pass

class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Node Editor Test")
        self.setGeometry(100, 100, 800, 600)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create layout
        layout = QVBoxLayout(central_widget)
        
        # Create registry
        registry = DataModelRegistry()
        registry.register_model(AddModel, category='Operations')
        registry.register_model(NumberSourceModel, category='Input')
        
        # Create scene
        scene = FlowScene(registry=registry)
        
        # Create view
        view = FlowView(scene)
        layout.addWidget(view)
        
        # Create nodes
        node1 = scene.create_node(NumberSourceModel)
        node2 = scene.create_node(NumberSourceModel)
        node3 = scene.create_node(AddModel)
        
        # Set node values
        node1.model._line_edit.setText('5')
        node2.model._line_edit.setText('10')
        
        # Position nodes
        node1.set_pos(100, 100)
        node2.set_pos(100, 200)
        node3.set_pos(300, 150)
        
        # Connect nodes
        scene.create_connection(node1[PortType.output][0], node3[PortType.input][0])
        scene.create_connection(node2[PortType.output][0], node3[PortType.input][1])

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
