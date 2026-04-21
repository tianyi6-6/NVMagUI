#!/usr/bin/env python3
# Simple node editor using PySide6

import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QLineEdit, QGraphicsView, QGraphicsScene,
    QGraphicsItem, QGraphicsPathItem, QMenu
)
from PySide6.QtGui import QPen, QBrush, QColor, QPainterPath, QFont, QPainter
from PySide6.QtCore import Qt, QPointF, QRectF, Signal

class NodePort(QGraphicsItem):
    """Node port for connections"""
    def __init__(self, node, port_type, index):
        super().__init__(node)
        self.node = node
        self.port_type = port_type  # 'input' or 'output'
        self.index = index
        self.radius = 6
        self.connections = []
    
    def boundingRect(self):
        return QRectF(-self.radius, -self.radius, 2 * self.radius, 2 * self.radius)
    
    def paint(self, painter, option, widget):
        if self.port_type == 'input':
            color = QColor(100, 100, 255)
        else:
            color = QColor(255, 100, 100)
        painter.setPen(QPen(color, 2))
        painter.setBrush(QBrush(color))
        painter.drawEllipse(self.boundingRect())
    
    def add_connection(self, connection):
        self.connections.append(connection)
    
    def remove_connection(self, connection):
        if connection in self.connections:
            self.connections.remove(connection)

class NodeConnection(QGraphicsPathItem):
    """Connection between nodes"""
    def __init__(self, start_port, end_port):
        super().__init__()
        self.start_port = start_port
        self.end_port = end_port
        self.start_port.add_connection(self)
        self.end_port.add_connection(self)
        self.update_path()
        self.setPen(QPen(QColor(150, 150, 150), 2))
    
    def update_path(self):
        start_pos = self.start_port.mapToScene(QPointF(0, 0))
        end_pos = self.end_port.mapToScene(QPointF(0, 0))
        path = QPainterPath(start_pos)
        # Create a simple cubic curve
        control1 = QPointF(start_pos.x() + 50, start_pos.y())
        control2 = QPointF(end_pos.x() - 50, end_pos.y())
        path.cubicTo(control1, control2, end_pos)
        self.setPath(path)
    
    def remove(self):
        self.start_port.remove_connection(self)
        self.end_port.remove_connection(self)
        self.scene().removeItem(self)

class Node(QGraphicsItem):
    """Base node class"""
    def __init__(self, title, inputs=0, outputs=0):
        super().__init__()
        self.title = title
        self.inputs = inputs
        self.outputs = outputs
        self.input_ports = []
        self.output_ports = []
        self.width = 150
        self.height = 100 + max(inputs, outputs) * 20
        self.setFlag(QGraphicsItem.ItemIsMovable)
        self.setFlag(QGraphicsItem.ItemIsSelectable)
        
        # Create ports
        for i in range(inputs):
            port = NodePort(self, 'input', i)
            port.setPos(-self.width/2, -self.height/2 + 40 + i * 20)
            self.input_ports.append(port)
        
        for i in range(outputs):
            port = NodePort(self, 'output', i)
            port.setPos(self.width/2, -self.height/2 + 40 + i * 20)
            self.output_ports.append(port)
    
    def boundingRect(self):
        return QRectF(-self.width/2, -self.height/2, self.width, self.height)
    
    def paint(self, painter, option, widget):
        # Draw node body
        painter.setPen(QPen(QColor(100, 100, 100), 2))
        if self.isSelected():
            painter.setBrush(QBrush(QColor(240, 240, 240)))
        else:
            painter.setBrush(QBrush(QColor(220, 220, 220)))
        painter.drawRect(self.boundingRect())
        
        # Draw title
        painter.setFont(QFont("Arial", 12, QFont.Bold))
        painter.drawText(QRectF(-self.width/2 + 10, -self.height/2 + 5, self.width - 20, 20),
                        Qt.AlignCenter, self.title)
        
        # Draw port labels
        painter.setFont(QFont("Arial", 10))
        for i, port in enumerate(self.input_ports):
            painter.drawText(QRectF(-self.width/2 + 10, -self.height/2 + 35 + i * 20, self.width/2 - 20, 20),
                            Qt.AlignLeft, f"Input {i+1}")
        for i, port in enumerate(self.output_ports):
            painter.drawText(QRectF(self.width/2 + 10, -self.height/2 + 35 + i * 20, self.width/2 - 20, 20),
                            Qt.AlignLeft, f"Output {i+1}")
    
    def itemChange(self, change, value):
        if change == QGraphicsItem.ItemPositionChange:
            # Update connections when node moves
            for port in self.input_ports + self.output_ports:
                for connection in port.connections:
                    connection.update_path()
        return super().itemChange(change, value)

class NodeEditorScene(QGraphicsScene):
    """Node editor scene"""
    def __init__(self):
        super().__init__()
        self.setBackgroundBrush(QBrush(QColor(200, 200, 200)))
        self.dragging_connection = None
        self.start_port = None
    
    def mousePressEvent(self, event):
        # Check if clicked on a port
        item = self.itemAt(event.scenePos(), QTransform())
        if isinstance(item, NodePort):
            self.start_port = item
            self.dragging_connection = NodeConnection(item, item)
            self.addItem(self.dragging_connection)
        else:
            super().mousePressEvent(event)
    
    def mouseMoveEvent(self, event):
        if self.dragging_connection:
            # Update the temporary connection path
            start_pos = self.start_port.mapToScene(QPointF(0, 0))
            end_pos = event.scenePos()
            path = QPainterPath(start_pos)
            control1 = QPointF(start_pos.x() + 50, start_pos.y())
            control2 = QPointF(end_pos.x() - 50, end_pos.y())
            path.cubicTo(control1, control2, end_pos)
            self.dragging_connection.setPath(path)
        else:
            super().mouseMoveEvent(event)
    
    def mouseReleaseEvent(self, event):
        if self.dragging_connection:
            # Check if released on a port
            item = self.itemAt(event.scenePos(), QTransform())
            if isinstance(item, NodePort) and item != self.start_port:
                # Validate connection (input to output)
                if self.start_port.port_type == 'output' and item.port_type == 'input':
                    # Remove temporary connection
                    self.removeItem(self.dragging_connection)
                    # Create real connection
                    connection = NodeConnection(self.start_port, item)
                    self.addItem(connection)
            else:
                # Remove temporary connection
                self.removeItem(self.dragging_connection)
            self.dragging_connection = None
            self.start_port = None
        else:
            super().mouseReleaseEvent(event)

class NodeEditorView(QGraphicsView):
    """Node editor view"""
    def __init__(self, scene):
        super().__init__(scene)
        self.setRenderHint(QPainter.Antialiasing)
        self.setDragMode(QGraphicsView.ScrollHandDrag)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorViewCenter)
    
    def wheelEvent(self, event):
        # Zoom in/out
        zoom_factor = 1.1
        if event.angleDelta().y() > 0:
            self.scale(zoom_factor, zoom_factor)
        else:
            self.scale(1/zoom_factor, 1/zoom_factor)

class MainWindow(QMainWindow):
    """Main application window"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 Node Editor Test")
        self.setGeometry(100, 100, 1000, 800)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create layout
        layout = QVBoxLayout(central_widget)
        
        # Create node editor scene and view
        self.scene = NodeEditorScene()
        self.view = NodeEditorView(self.scene)
        layout.addWidget(self.view)
        
        # Create node toolbar
        toolbar = QHBoxLayout()
        
        # Add device manager node button
        device_manager_btn = QPushButton("Device Manager")
        device_manager_btn.clicked.connect(lambda: self.add_node("Device Manager", 1, 1))
        toolbar.addWidget(device_manager_btn)
        
        # Add oscilloscope node button
        oscilloscope_btn = QPushButton("Oscilloscope")
        oscilloscope_btn.clicked.connect(lambda: self.add_node("Oscilloscope", 1, 1))
        toolbar.addWidget(oscilloscope_btn)
        
        # Add spectrum node button
        spectrum_btn = QPushButton("Spectrum")
        spectrum_btn.clicked.connect(lambda: self.add_node("Spectrum", 1, 1))
        toolbar.addWidget(spectrum_btn)
        
        # Add PID control node button
        pid_btn = QPushButton("PID Control")
        pid_btn.clicked.connect(lambda: self.add_node("PID Control", 2, 1))
        toolbar.addWidget(pid_btn)
        
        layout.addLayout(toolbar)
        
        # Add some initial nodes
        self.add_node("Config", 0, 1, 100, 100)
        self.add_node("Device Manager", 1, 1, 300, 100)
        self.add_node("Oscilloscope", 1, 1, 500, 100)
        self.add_node("PID Control", 2, 1, 700, 100)
    
    def add_node(self, title, inputs, outputs, x=0, y=0):
        """Add a node to the scene"""
        node = Node(title, inputs, outputs)
        node.setPos(x, y)
        self.scene.addItem(node)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
