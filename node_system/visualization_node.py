#!/usr/bin/env python3
# Data visualization node for NVMagUI refactoring

import pyqtgraph as pg
from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtCore import Qt
import qtpynodeeditor as nodeeditor
from qtpynodeeditor import NodeDataModel, NodeData, NodeDataType, Port, PortType

from .node_data import MeasurementData, SignalData

class DataVisualizationNode(NodeDataModel):
    """Data visualization node"""
    name = "Data Visualization"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 0,
    }
    port_caption = {
        'input': {0: 'Data'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._data = None
        self._widget = None
        self._plot = None
        self._curve = None
        self._data_buffer = []
        self._time_buffer = []
        self._buffer_size = 1000
    
    data_type = MeasurementData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0:
            if isinstance(data, MeasurementData):
                self._data = data.data
                self._update_plot()
            elif isinstance(data, SignalData):
                self._data = data.signal
                self._update_plot()
    
    def out_data(self, port: int) -> NodeData:
        return None
    
    def embedded_widget(self) -> QWidget:
        """Get embedded widget"""
        if not self._widget:
            self._create_widget()
        return self._widget
    
    def _create_widget(self):
        """Create visualization widget"""
        self._widget = QWidget()
        layout = QVBoxLayout(self._widget)
        
        # Create plot widget
        self._plot = pg.PlotWidget()
        self._plot.setLabel('left', 'Value')
        self._plot.setLabel('bottom', 'Time')
        self._plot.showGrid(x=True, y=True)
        
        # Create curve
        self._curve = self._plot.plot(pen='y')
        
        layout.addWidget(self._plot)
        self._widget.setMinimumSize(400, 300)
    
    def _update_plot(self):
        """Update plot with new data"""
        if not self._plot or not self._data:
            return
        
        import time
        current_time = time.time()
        
        # Add data to buffer
        if isinstance(self._data, dict) and 'data' in self._data:
            # Measurement data
            data_values = self._data['data']
            for value in data_values:
                self._time_buffer.append(current_time)
                self._data_buffer.append(value)
        elif isinstance(self._data, list):
            # Signal data
            for value in self._data:
                self._time_buffer.append(current_time)
                self._data_buffer.append(value)
        else:
            # Single value
            self._time_buffer.append(current_time)
            self._data_buffer.append(self._data)
        
        # Limit buffer size
        if len(self._time_buffer) > self._buffer_size:
            self._time_buffer = self._time_buffer[-self._buffer_size:]
            self._data_buffer = self._data_buffer[-self._buffer_size:]
        
        # Update plot
        self._curve.setData(self._time_buffer, self._data_buffer)

class SpectrumVisualizationNode(NodeDataModel):
    """Spectrum visualization node"""
    name = "Spectrum Visualization"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 0,
    }
    port_caption = {
        'input': {0: 'Spectrum Data'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._data = None
        self._widget = None
        self._plot = None
        self._curve = None
    
    data_type = MeasurementData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, MeasurementData):
            self._data = data.data
            self._update_plot()
    
    def out_data(self, port: int) -> NodeData:
        return None
    
    def embedded_widget(self) -> QWidget:
        """Get embedded widget"""
        if not self._widget:
            self._create_widget()
        return self._widget
    
    def _create_widget(self):
        """Create visualization widget"""
        self._widget = QWidget()
        layout = QVBoxLayout(self._widget)
        
        # Create plot widget
        self._plot = pg.PlotWidget()
        self._plot.setLabel('left', 'Amplitude')
        self._plot.setLabel('bottom', 'Frequency')
        self._plot.showGrid(x=True, y=True)
        
        # Create curve
        self._curve = self._plot.plot(pen='y')
        
        layout.addWidget(self._plot)
        self._widget.setMinimumSize(400, 300)
    
    def _update_plot(self):
        """Update plot with new data"""
        if not self._plot or not self._data:
            return
        
        # Extract frequency and amplitude data
        if isinstance(self._data, dict) and 'data' in self._data:
            spectrum_data = self._data['data']
            if isinstance(spectrum_data, list) and len(spectrum_data) > 0:
                # Assume data is in format [(freq1, amp1), (freq2, amp2), ...]
                if isinstance(spectrum_data[0], (list, tuple)) and len(spectrum_data[0]) == 2:
                    frequencies = [item[0] for item in spectrum_data]
                    amplitudes = [item[1] for item in spectrum_data]
                    self._curve.setData(frequencies, amplitudes)
