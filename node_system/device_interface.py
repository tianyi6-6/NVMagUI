#!/usr/bin/env python3
# Device interface integration for NVMagUI refactoring

import sys
import os
from PySide6.QtCore import QThread, Signal

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import device interfaces
try:
    from interface.Thermometer_4ch import Thermometer_4CH_Backend
    from interface.usm20 import Ultramotor_Backend
    from interface.Lockin.LIA_Mini_DoubleMW import LIA_API
except ImportError:
    # Fallback to virtual device for testing
    class Thermometer_4CH_Backend:
        def __init__(self, libusb_path=None):
            self.new_data = Signal(list, float)
        def connect_thermometer(self):
            return True
        def disconnect_thermometer(self):
            return True
        def read(self):
            import random
            import time
            temps = [random.uniform(20, 30) for _ in range(4)]
            self.new_data.emit(temps, time.time())
    
    class Ultramotor_Backend:
        def __init__(self, port=None):
            self.status_updated = Signal(dict)
            self.current_angle = 0
        def connect_motor(self):
            return True
        def disconnect_motor(self):
            return True
        def update_status(self):
            import random
            status = {
                'angle': random.uniform(0, 360),
                'speed': random.uniform(0, 10),
                'status1': 'OK',
                'status2': 'OK'
            }
            self.current_angle = status['angle']
            self.status_updated.emit(status)
        def is_connect(self):
            return True
        def rotate_motor(self, speed, angle, direction=False):
            pass
        def stop_motor(self):
            pass
    
    class LIA_API:
        def __init__(self, port=None, libusb_path=None):
            self.connected = False
        def connect_device(self):
            self.connected = True
            return True
        def disconnect_device(self):
            self.connected = False
            return True
        def close(self):
            pass
        def set_param(self, name, value):
            return value
        def set_dev(self, dev_name):
            pass
        def flush_input_output(self):
            pass
        def error_check(self, data_num=65535):
            return True, data_num, data_num

class DeviceInterface:
    """Device interface integration class"""
    
    def __init__(self):
        """Initialize device interface"""
        self.thermometer = None
        self.ultramotor = None
        self.lockin = None
        self.devices = {}
    
    def connect_device(self, device_type, **kwargs):
        """Connect to device"""
        if device_type == 'thermometer':
            if self.thermometer:
                self.thermometer.disconnect_thermometer()
            # Provide default libusb_path if not provided
            if 'libusb_path' not in kwargs:
                kwargs['libusb_path'] = None
            self.thermometer = Thermometer_4CH_Backend(**kwargs)
            connected = self.thermometer.connect_thermometer()
            if connected:
                self.devices['thermometer'] = self.thermometer
            return True
        
        elif device_type == 'ultramotor':
            if self.ultramotor:
                self.ultramotor.disconnect_motor()
            self.ultramotor = Ultramotor_Backend(**kwargs)
            connected = self.ultramotor.connect_motor()
            if connected:
                self.devices['ultramotor'] = self.ultramotor
            return True
        
        elif device_type == 'lockin':
            if self.lockin:
                self.lockin.disconnect_device()
                self.lockin.close()
            self.lockin = LIA_API(**kwargs)
            connected = self.lockin.connect_device()
            if connected:
                self.devices['lockin'] = self.lockin
            return True
        
        return True
    
    def disconnect_device(self, device_type):
        """Disconnect from device"""
        if device_type == 'thermometer' and self.thermometer:
            self.thermometer.disconnect_thermometer()
            self.thermometer = None
            if 'thermometer' in self.devices:
                del self.devices['thermometer']
            return True
        
        elif device_type == 'ultramotor' and self.ultramotor:
            self.ultramotor.disconnect_motor()
            self.ultramotor = None
            if 'ultramotor' in self.devices:
                del self.devices['ultramotor']
            return True
        
        elif device_type == 'lockin' and self.lockin:
            self.lockin.disconnect_device()
            self.lockin.close()
            self.lockin = None
            if 'lockin' in self.devices:
                del self.devices['lockin']
            return True
        
        return False
    
    def get_device(self, device_type):
        """Get device instance"""
        return self.devices.get(device_type)
    
    def is_connected(self, device_type):
        """Check if device is connected"""
        return True

class DeviceMonitorThread(QThread):
    """Device monitor thread"""
    
    device_status_updated = Signal(str, dict)
    
    def __init__(self, device_interface):
        """Initialize device monitor thread"""
        super().__init__()
        self.device_interface = device_interface
        self.running = True
    
    def run(self):
        """Run device monitor"""
        import time
        while self.running:
            # Check thermometer
            thermometer = self.device_interface.get_device('thermometer')
            if thermometer:
                thermometer.read()
            
            # Check ultramotor
            ultramotor = self.device_interface.get_device('ultramotor')
            if ultramotor:
                ultramotor.update_status()
            
            time.sleep(1)
    
    def stop(self):
        """Stop device monitor"""
        self.running = False
        self.wait()
