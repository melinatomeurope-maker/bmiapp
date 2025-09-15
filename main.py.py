from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix. textinput import TextInput
from unicodedata import category


class BMIApp(App):
    def build(self):
        self.layout = BoxLayout(orientation = "vertical", padding = 10,spacing=20)
#title
        self.layout.add_widget(Label(text="BMI Calculator",font_size = 20))
#weight
        self.weight_input = TextInput(hint_text="Enter Weight (kg) :",multiline = False,input_filter= "float")
        self.layout.add_widget(self.weight_input)
 #height
        self.height_input = TextInput(hint_text="Enter Height (m) :", multiline=False, input_filter="float")
        self.layout.add_widget(self.height_input)
#button
        self.button = Button(text="Calculate",font_size = 20)
        self.layout.add_widget(self.button)
        self.button.bind(on_press=self.calculate_bmi)
# result
        self.result_label = Label(text="Your result is appear here: ", font_size=20)
        self.layout.add_widget(self.result_label)
        return self.layout

    def calculate_bmi(self,instance):
        weight = float(self.weight_input.text)
        height = float(self.height_input.text)
        bmi = weight / height**2

        if bmi < 18.5:
            category= "Underweight"
        elif 18.5 <= bmi < 25:
            category= "Normal"
        elif 25 <= bmi < 30:
            category= "Overweight"
        else:
            category= "Obese"

        self.result_label.text = f"Your BMI is : {bmi:.2f} ({category})"



BMIApp().run()