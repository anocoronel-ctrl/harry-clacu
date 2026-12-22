from kivy.metrics import dp
from kivy.utils import get_color_from_hex
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDFillRoundFlatButton, MDRaisedButton, MDFlatButton
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.scrollview import MDScrollView

# Paleta de alta legibilidad: blanco, gris, negro + acento rojo en textos
BG_BLACK = get_color_from_hex("#0D0D0D")
PANEL_DARK = get_color_from_hex("#1C1C1E")
KEY_WHITE = get_color_from_hex("#F3F4F6")
KEY_GRAY = get_color_from_hex("#D1D5DB")
KEY_BLACK = get_color_from_hex("#141414")
RED_TEXT = get_color_from_hex("#B91C1C")
RED_BRIGHT = get_color_from_hex("#F87171")
TEXT_WHITE = get_color_from_hex("#FFFFFF")
TEXT_GRAY = get_color_from_hex("#E5E7EB")


class CalculatorApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.expression = ""
        self.history = []

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Red"

        root = MDBoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(8),
            md_bg_color=BG_BLACK,
        )

        # Historial scrollable (fondo gris oscuro, texto claro legible)
        history_box = MDBoxLayout(
            orientation="vertical",
            padding=dp(10),
            size_hint_y=0.26,
            md_bg_color=PANEL_DARK,
            radius=[dp(12), dp(12), dp(12), dp(12)],
        )
        self.history_label = MDLabel(
            text="Historial vacío",
            halign="right",
            size_hint_y=None,
            text_color=TEXT_GRAY,
        )
        self.history_label.bind(texture_size=self._update_history_height)

        scroll = MDScrollView()
        scroll.add_widget(self.history_label)
        history_box.add_widget(scroll)
        root.add_widget(history_box)

        # Pantalla principal (blanco puro sobre negro/gris para máxima lectura)
        display_box = MDBoxLayout(
            padding=dp(12),
            size_hint_y=0.16,
            md_bg_color=KEY_BLACK,
            radius=[dp(12), dp(12), dp(12), dp(12)],
        )
        self.display = MDLabel(
            text="0",
            halign="right",
            valign="middle",
            font_style="H3",
            text_color=TEXT_WHITE,
        )
        display_box.add_widget(self.display)
        root.add_widget(display_box)

        # Teclado
        buttons = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["CLR_H", "0", ".", "="],
        ]

        grid = MDGridLayout(cols=4, spacing=dp(8), size_hint_y=0.58)
        for row in buttons:
            for key in row:
                label = "Hist×" if key == "CLR_H" else key

                if key in ("C", "⌫", "CLR_H"):
                    btn = MDFlatButton(
                        text=label,
                        size_hint=(1, 1),
                        md_bg_color=KEY_GRAY,
                        text_color=RED_TEXT,
                        on_release=lambda _, k=key: self.on_key(k),
                    )
                elif key in ("=", "/", "*", "-", "+", "%"):
                    btn = MDFillRoundFlatButton(
                        text=label,
                        size_hint=(1, 1),
                        md_bg_color=KEY_BLACK,
                        text_color=RED_BRIGHT,
                        on_release=lambda _, k=key: self.on_key(k),
                    )
                else:
                    btn = MDRaisedButton(
                        text=label,
                        size_hint=(1, 1),
                        md_bg_color=KEY_WHITE,
                        text_color=RED_TEXT,
                        on_release=lambda _, k=key: self.on_key(k),
                    )
                grid.add_widget(btn)

        root.add_widget(grid)
        return root

    def _update_history_height(self, instance, value):
        instance.height = max(value[1], dp(40))

    def on_key(self, key: str):
        if key == "C":
            self.expression = ""
            self.display.text = "0"
            self.display.text_color = TEXT_WHITE
        elif key == "⌫":
            self.expression = self.expression[:-1]
            self.display.text = self.expression or "0"
            self.display.text_color = TEXT_WHITE
        elif key == "CLR_H":
            self.history.clear()
            self.history_label.text = "Historial vacío"
        elif key == "=":
            self._evaluate()
        else:
            if self.display.text == "Error":
                self.expression = ""
            self.display.text_color = TEXT_WHITE
            self.expression += key
            self.display.text = self.expression

    def _evaluate(self):
        if not self.expression:
            return
        expr = self.expression.replace("%", "/100")
        try:
            result = eval(expr, {"__builtins__": None}, {})
            if isinstance(result, float):
                result = round(result, 8)
            result_str = str(result)
            self.history.append(f"{self.expression} = {result_str}")
            self.history_label.text = "\n".join(self.history[-20:])
            self.display.text = result_str
            self.display.text_color = RED_BRIGHT
            self.expression = result_str
        except Exception:
            self.display.text = "Error"
            self.display.text_color = RED_BRIGHT
            self.expression = ""


if __name__ == "__main__":
    CalculatorApp().run()