from pywinauto import Application

app = Application(backend="uia").connect(path="mspaint.exe")
paint_window = app.window(class_name="MSPaintApp")
paint_window.print_control_identifiers()
