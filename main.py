from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

from logic import hitung_total


class KasirLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=16, spacing=10, **kwargs)

        self.input_harga = TextInput(hint_text="Harga satuan", input_filter="float", multiline=False)
        self.input_jumlah = TextInput(hint_text="Jumlah barang", input_filter="int", multiline=False)
        self.input_diskon = TextInput(hint_text="Diskon (%) - opsional", input_filter="float", multiline=False)

        btn_hitung = Button(text="Hitung Total", size_hint_y=None, height=110)
        btn_hitung.bind(on_press=self.proses_hitung)

        self.label_hasil = Label(text="Hasil akan muncul di sini", halign="center", valign="middle")
        self.label_hasil.bind(size=self.label_hasil.setter("text_size"))

        self.add_widget(self.input_harga)
        self.add_widget(self.input_jumlah)
        self.add_widget(self.input_diskon)
        self.add_widget(btn_hitung)
        self.add_widget(self.label_hasil)

    def proses_hitung(self, _instance):
        try:
            harga = float(self.input_harga.text or 0)
            jumlah = int(self.input_jumlah.text or 0)
            diskon = float(self.input_diskon.text or 0)
            hasil = hitung_total(harga, jumlah, diskon)
            self.label_hasil.text = (
                f"Subtotal: {hasil['subtotal']:.2f}\n"
                f"Potongan: {hasil['potongan']:.2f}\n"
                f"Total: {hasil['total']:.2f}"
            )
        except ValueError as err:
            self.label_hasil.text = f"Error: {err}"


class KasirApp(App):
    def build(self):
        return KasirLayout()


if __name__ == "__main__":
    KasirApp().run()
