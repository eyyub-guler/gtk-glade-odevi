import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk


class MyWindow:
    def __init__(self):

        # Glade dosyasını yükle
        self.builder = Gtk.Builder()
        self.builder.add_from_file("main.glade")

        # Window
        self.window = self.builder.get_object("main_window")

        # Buttons
        self.button1 = self.builder.get_object("button1")
        self.button2 = self.builder.get_object("button2")
        self.button3 = self.builder.get_object("button3")

        # Events
        self.button1.connect("clicked", self.on_button1_clicked)
        self.button2.connect("clicked", self.on_button2_clicked)
        self.button3.connect("clicked", self.on_button3_clicked)

        # Close event
        self.window.connect("destroy", Gtk.main_quit)

    # Logic
    def on_button1_clicked(self, widget):
        print("Merhabalar Gazi!")

    def on_button2_clicked(self, widget):
        print("Merhabalar GaziSiber!")

    def on_button3_clicked(self, widget):
        print("Merhabalar GaziSiber Özgür Yazılım!")


app = MyWindow()
app.window.show_all()
Gtk.main()
