from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

def my_code():
    return "En code run aachu!"

class MyLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.label = Label(text="App Ready")
        btn = Button(text="START", size_hint=(1, 0.3))
        btn.bind(on_press=self.run_code)
        self.add_widget(self.label)
        self.add_widget(btn)

    def run_code(self, instance):
        result = my_code()
        self.label.text = str(result)

class MyApp(App):
    def build(self):
        return MyLayout()

if __name__ == "__main__":
    MyApp().run()
