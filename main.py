
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.04, 0.05, 0.09, 1)

class JooModLab(App):
    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="JOO MOD LAB",
            font_size="30sp",
            bold=True,
            color=(0.2, 0.7, 1, 1),
            size_hint_y=None,
            height=70
        )
        root.add_widget(title)

        subtitle = Label(
            text="محرر موارد الألعاب والتطبيقات",
            font_size="18sp",
            size_hint_y=None,
            height=45
        )
        root.add_widget(subtitle)

        buttons = [
            "اختيار ملف APK",
            "تعديل الصور والموارد",
            "إضافة موارد",
            "حذف موارد",
            "معلومات التطبيق",
        ]

        for name in buttons:
            btn = Button(
                text=name,
                font_size="18sp",
                size_hint_y=None,
                height=60,
                background_normal="",
                background_color=(0.08, 0.35, 0.65, 1)
            )
            root.add_widget(btn)

        root.add_widget(Label(
            text="JOO MOD LAB  •  Version 1.0",
            font_size="12sp",
            size_hint_y=None,
            height=35
        ))

        return root

JooModLab().run()
