import os

from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtGui import QIcon
from .i18n import remove_translator, tr
try:
    from qgis.PyQt.QtGui import QAction
except ImportError:
    from qgis.PyQt.QtWidgets import QAction


class CogoWorkbench:
    def __init__(self, iface):
        self.iface = iface
        self.dock = None

    def initGui(self):
        self.action = QAction(QIcon(os.path.join(os.path.dirname(__file__), 'icon.png')),
                              tr('COGO Workbench'), self.iface.mainWindow())
        self.action.triggered.connect(self.show)
        self.iface.addPluginToVectorMenu(tr('COGO Workbench'), self.action)
        self.iface.addToolBarIcon(self.action)

    def show(self):
        if self.dock is None:
            from .dock import CogoDock
            self.dock = CogoDock(self.iface)
            self.iface.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock)
        self.dock.show()
        self.dock.raise_()

    def unload(self):
        try:
            self._unload_gui()
        finally:
            remove_translator(getattr(self, "_translator", None))
            self._translator = None

    def _unload_gui(self):
        if self.dock is not None:
            self.dock.cleanup()
            self.iface.removeDockWidget(self.dock)
            self.dock.deleteLater()
        self.iface.removePluginVectorMenu(tr('COGO Workbench'), self.action)
        self.iface.removeToolBarIcon(self.action)
        self.action.deleteLater()
