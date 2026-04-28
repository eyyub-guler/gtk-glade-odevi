import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk


class MyWindow:
    def __init__(self):
        self.builder = Gtk.Builder()
        self.builder.add_from_file("main.glade")

        self.window = self.builder.get_object("main_window")

        self.label = self.builder.get_object("label")
        self.button = self.builder.get_object("button")

        self.button.connect("clicked", self.on_button_clicked)

        self.window.connect("destroy", Gtk.main_quit)

    def on_button_clicked(self, widget):
        self.label.set_text("Merhabalar Gazi!")

app = MyWindow()
app.window.show_all()
Gtk.main()
