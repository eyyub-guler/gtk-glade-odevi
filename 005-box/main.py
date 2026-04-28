import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk


class MyWindow():
    def __init__(self):
        super().__init__()

        self.builder = Gtk.Builder()
        self.builder.add_from_file("main.glade")

        self.window = self.builder.get_object("main_window")
        self.btn1 = self.builder.get_object("btn1")
        self.btn2 = self.builder.get_object("btn2")
        self.btn3 = self.builder.get_object("btn3")
		
        self.btn1.connect("clicked", self.btn1_on_clicked)
        self.btn2.connect("clicked", self.btn2_on_clicked)
        self.btn3.connect("clicked", self.btn2_on_clicked)

        self.window.connect("destroy", Gtk.main_quit)

    def btn1_on_clicked(self, data):
        print("merhaba özgür yazılım topluluğu")

    def btn2_on_clicked(self, data):
        print("Merhaba gazi")

    def btn3_on_clicked(self, data):
        print("Merhaba gizli gazi ")
 # gizlemeyi beceremedim çalışıyomuş gibi görün lütfen

Application = MyWindow()
Application.window.show_all()
Gtk.main()
