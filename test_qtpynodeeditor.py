#!/usr/bin/env python3
# Test script for qtpynodeeditor library

import sys
from PySide6.QtWidgets import QApplication
import qtpynodeeditor as nodeeditor
from qtpynodeeditor import FlowScene, FlowView
from qtpynodeeditor.examples.calculator import main

if __name__ == "__main__":
    app = QApplication(sys.argv)
    scene, view, nodes = main(app)
    view.show()
    sys.exit(app.exec_())
