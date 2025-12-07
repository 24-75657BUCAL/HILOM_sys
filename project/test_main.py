# test_hilom_app.py
import sys
import pytest
from PyQt5.QtWidgets import QApplication
from PyQt5.QtTest import QTest

# Correct import of your main window
from dash_board import HiLOMMain


@pytest.fixture(scope="session")
def app():
    """Create QApplication only once for all tests."""
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    return app


def test_main_window_launch(app):
    """Test if HiLOMMain window launches correctly."""
    window = HiLOMMain()

    # Show window
    window.show()

    QTest.qWait(200)

    assert window is not None
    assert window.isVisible()
    assert isinstance(window, HiLOMMain)

    window.close()
