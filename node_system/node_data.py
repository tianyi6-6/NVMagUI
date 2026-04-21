#!/usr/bin/env python3
# Node data structures for NVMagUI refactoring

import qtpynodeeditor as nodeeditor
from qtpynodeeditor import (NodeData, NodeDataModel, NodeDataType, 
                            NodeValidationState, Port, PortType)

# Define common data types
class DeviceConfigData(NodeData):
    """Device configuration data"""
    data_type = NodeDataType("device_config", "Device Config")
    
    def __init__(self, config=None):
        super().__init__()
        self.config = config or {}

class MeasurementData(NodeData):
    """Measurement data"""
    data_type = NodeDataType("measurement", "Measurement")
    
    def __init__(self, data=None):
        super().__init__()
        self.data = data or {}

class SignalData(NodeData):
    """Signal data"""
    data_type = NodeDataType("signal", "Signal")
    
    def __init__(self, signal=None):
        super().__init__()
        self.signal = signal or []

class DeviceStateData(NodeData):
    """Device state data"""
    data_type = NodeDataType("device_state", "Device State")
    
    def __init__(self, state=None):
        super().__init__()
        self.state = state or {}

class ConfigData(NodeData):
    """General configuration data"""
    data_type = NodeDataType("config", "Config")
    
    def __init__(self, config=None):
        super().__init__()
        self.config = config or {}

# Device management node
class DeviceManagerNode(NodeDataModel):
    """Device management node"""
    name = "Device Manager"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 1,
    }
    port_caption = {
        'input': {0: 'Config'},
        'output': {0: 'Device State'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._device_state = {}
        self._config = {}
        self._device_interface = None
        self._device_monitor = None
    
    data_type = DeviceStateData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, ConfigData):
            self._config = data.config
            self._initialize_device()
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return DeviceStateData(self._device_state)
        return None
    
    def _initialize_device(self):
        # 初始化设备连接
        from .device_interface import DeviceInterface, DeviceMonitorThread
        
        # Create device interface
        self._device_interface = DeviceInterface()
        
        # Connect to devices
        device_id = self._config.get('device_id', 'dev1')
        address = self._config.get('address', '192.168.1.100')
        
        # Connect to lockin amplifier
        lockin_connected = self._device_interface.connect_device('lockin', port=address)
        
        # Connect to thermometer
        thermometer_connected = self._device_interface.connect_device('thermometer')
        
        # Connect to ultramotor
        ultramotor_connected = self._device_interface.connect_device('ultramotor')
        
        # Update device state
        self._device_state = {
            'connected': lockin_connected,
            'device_id': device_id,
            'status': 'ready' if lockin_connected else 'disconnected',
            'config': self._config,
            'devices': {
                'lockin': lockin_connected,
                'thermometer': thermometer_connected,
                'ultramotor': ultramotor_connected
            }
        }
        
        # Start device monitor thread
        if lockin_connected:
            self._device_monitor = DeviceMonitorThread(self._device_interface)
            self._device_monitor.device_status_updated.connect(self.on_device_status_updated)
            self._device_monitor.start()
        
        self.data_updated.emit(0)
    
    def on_device_status_updated(self, device_type, status):
        """Handle device status updated"""
        if 'devices' not in self._device_state:
            self._device_state['devices'] = {}
        self._device_state['devices'][device_type] = status
        self.data_updated.emit(0)
    
    def __del__(self):
        """Clean up"""
        if self._device_monitor:
            self._device_monitor.stop()
        if self._device_interface:
            # Disconnect all devices
            for device_type in ['lockin', 'thermometer', 'ultramotor']:
                self._device_interface.disconnect_device(device_type)

# Oscilloscope AC node
class OscilloscopeACNode(NodeDataModel):
    """Oscilloscope AC mode node"""
    name = "Oscilloscope AC"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 1,
    }
    port_caption = {
        'input': {0: 'Device State'},
        'output': {0: 'Measurement'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._device_state = None
        self._measurement = None
    
    data_type = MeasurementData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, DeviceStateData):
            self._device_state = data.state
            self._process_data()
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return MeasurementData(self._measurement)
        return None
    
    def _process_data(self):
        # Process data and generate measurement
        if self._device_state:
            self._measurement = {"type": "AC", "data": []}
            self.data_updated.emit(0)

# Oscilloscope DC node
class OscilloscopeDCNode(NodeDataModel):
    """Oscilloscope DC mode node"""
    name = "Oscilloscope DC"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 1,
    }
    port_caption = {
        'input': {0: 'Device State'},
        'output': {0: 'Measurement'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._device_state = None
        self._measurement = None
    
    data_type = MeasurementData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, DeviceStateData):
            self._device_state = data.state
            self._process_data()
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return MeasurementData(self._measurement)
        return None
    
    def _process_data(self):
        # Process data and generate measurement
        if self._device_state:
            self._measurement = {"type": "DC", "data": []}
            self.data_updated.emit(0)

# CW spectrum node
class CWSpectrumNode(NodeDataModel):
    """CW spectrum data acquisition node"""
    name = "CW Spectrum"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 1,
    }
    port_caption = {
        'input': {0: 'Device State'},
        'output': {0: 'Measurement'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._device_state = None
        self._measurement = None
    
    data_type = MeasurementData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, DeviceStateData):
            self._device_state = data.state
            self._process_data()
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return MeasurementData(self._measurement)
        return None
    
    def _process_data(self):
        # Process data and generate measurement
        if self._device_state:
            self._measurement = {"type": "CW", "data": []}
            self.data_updated.emit(0)

# PID control node
class PIDControlNode(NodeDataModel):
    """PID control node"""
    name = "PID Control"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 2,
        'output': 1,
    }
    port_caption = {
        'input': {0: 'Device State', 1: 'Measurement'},
        'output': {0: 'Control Signal'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._device_state = None
        self._measurement = None
        self._control_signal = None
    
    data_type = SignalData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, DeviceStateData):
            self._device_state = data.state
        elif port.type == PortType.input and port.index == 1 and isinstance(data, MeasurementData):
            self._measurement = data.data
        self._process_data()
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return SignalData(self._control_signal)
        return None
    
    def _process_data(self):
        # Process data and generate control signal
        if self._device_state and self._measurement:
            self._control_signal = []
            self.data_updated.emit(0)

# Config node
class ConfigNode(NodeDataModel):
    """Configuration node"""
    name = "Config"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 0,
        'output': 1,
    }
    port_caption = {
        'output': {0: 'Config'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._config = {
            'device_id': 'dev1',
            'baud_rate': 9600,
            'timeout': 5,
            'address': '192.168.1.100'
        }
    
    data_type = ConfigData.data_type
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return ConfigData(self._config)
        return None

# LIA IIR DC node
class LIAIIRDCNode(NodeDataModel):
    """LIA IIR DC mode node"""
    name = "LIA IIR DC"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 1,
    }
    port_caption = {
        'input': {0: 'Device State'},
        'output': {0: 'Measurement'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._device_state = None
        self._measurement = None
    
    data_type = MeasurementData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, DeviceStateData):
            self._device_state = data.state
            self._process_data()
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return MeasurementData(self._measurement)
        return None
    
    def _process_data(self):
        # Process data and generate measurement
        if self._device_state:
            self._measurement = {"type": "LIA_IIR_DC", "data": []}
            self.data_updated.emit(0)

# DC CW Spectrum node
class DCCWSpectrumNode(NodeDataModel):
    """DC CW spectrum data acquisition node"""
    name = "DC CW Spectrum"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 1,
    }
    port_caption = {
        'input': {0: 'Device State'},
        'output': {0: 'Measurement'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._device_state = None
        self._measurement = None
    
    data_type = MeasurementData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, DeviceStateData):
            self._device_state = data.state
            self._process_data()
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return MeasurementData(self._measurement)
        return None
    
    def _process_data(self):
        # Process data and generate measurement
        if self._device_state:
            self._measurement = {"type": "DC_CW", "data": []}
            self.data_updated.emit(0)

# All Optical CW Spectrum node
class AllOpticalCWSpectrumNode(NodeDataModel):
    """All optical CW spectrum data acquisition node"""
    name = "All Optical CW Spectrum"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 1,
    }
    port_caption = {
        'input': {0: 'Device State'},
        'output': {0: 'Measurement'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._device_state = None
        self._measurement = None
    
    data_type = MeasurementData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, DeviceStateData):
            self._device_state = data.state
            self._process_data()
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return MeasurementData(self._measurement)
        return None
    
    def _process_data(self):
        # Process data and generate measurement
        if self._device_state:
            self._measurement = {"type": "All_Optical_CW", "data": []}
            self.data_updated.emit(0)

# Laser Phase Optimization node
class LaserPhaseOptimizationNode(NodeDataModel):
    """Laser phase optimization node"""
    name = "Laser Phase Optimization"
    caption_visible = True
    port_caption_visible = True
    num_ports = {
        'input': 1,
        'output': 1,
    }
    port_caption = {
        'input': {0: 'Device State'},
        'output': {0: 'Optimization Result'}
    }
    
    def __init__(self, style=None):
        super(NodeDataModel, self).__init__()
        if style is None:
            import qtpynodeeditor as nodeeditor
            style = nodeeditor.style.default_style
        self._style = style
        self._device_state = None
        self._optimization_result = None
    
    data_type = MeasurementData.data_type
    
    def set_in_data(self, data: NodeData, port: Port):
        if port.type == PortType.input and port.index == 0 and isinstance(data, DeviceStateData):
            self._device_state = data.state
            self._optimize_phase()
    
    def out_data(self, port: int) -> NodeData:
        if port == 0:
            return MeasurementData(self._optimization_result)
        return None
    
    def _optimize_phase(self):
        # Process data and generate optimization result
        if self._device_state:
            self._optimization_result = {"type": "Laser_Phase_Optimization", "data": []}
            self.data_updated.emit(0)
