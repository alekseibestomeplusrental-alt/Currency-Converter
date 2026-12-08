import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.network.urlrequest import UrlRequest

CURRENCIES = ['USD', 'EUR', 'TRY', 'RUB']

class ConverterApp(App):
    def build(self):
        self.title = 'Currency Converter'
        self.rates = {}
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        layout.add_widget(Label(text='Currency Converter', font_size='24sp', size_hint=(1, 0.2)))
        
        layout.add_widget(Label(text='Amount:', size_hint=(1, 0.1)))
        self.amount_input = TextInput(text='1', multiline=False, size_hint=(1, 0.1), input_filter='float')
        layout.add_widget(self.amount_input)
        
        grid = GridLayout(cols=2, size_hint=(1, 0.2))
        
        grid.add_widget(Label(text='From:'))
        self.from_currency = Spinner(text='USD', values=CURRENCIES, size_hint=(1, None), height=44)
        grid.add_widget(self.from_currency)
        
        grid.add_widget(Label(text='To:'))
        self.to_currency = Spinner(text='TRY', values=CURRENCIES, size_hint=(1, None), height=44)
        grid.add_widget(self.to_currency)
        
        layout.add_widget(grid)
        
        self.convert_btn = Button(text='Convert', size_hint=(1, 0.15), background_color=(0.1, 0.6, 0.1, 1))
        self.convert_btn.bind(on_press=self.convert_currency)
        layout.add_widget(self.convert_btn)
        
        self.result_label = Label(text='Result: ---', font_size='20sp', size_hint=(1, 0.2))
        layout.add_widget(self.result_label)
        
        self.update_btn = Button(text='Update Rates', size_hint=(1, 0.1), background_color=(0.1, 0.4, 0.8, 1))
        self.update_btn.bind(on_press=self.fetch_rates)
        layout.add_widget(self.update_btn)
        
        self.fetch_rates()
        
        return layout

    def fetch_rates(self, *args):
        url = "https://open.er-api.com/v6/latest/USD"
        
        def on_success(req, result):
            if result and 'rates' in result:
                self.rates = result['rates']
                self.result_label.text = "Rates updated!"
            else:
                self.result_label.text = "Error loading rates"

        def on_failure(req, result):
            self.result_label.text = "Network error"
            
        UrlRequest(url, on_success=on_success, on_failure=on_failure)

    def convert_currency(self, instance):
        try:
            amount = float(self.amount_input.text)
            from_cur = self.from_currency.text
            to_cur = self.to_currency.text
            
            if not self.rates:
                self.result_label.text = "Press Update Rates first"
                return
                
            if from_cur == 'USD':
                usd_amount = amount
            else:
                usd_amount = amount / self.rates.get(from_cur, 1)
                
            if to_cur == 'USD':
                final_amount = usd_amount
            else:
                final_amount = usd_amount * self.rates.get(to_cur, 1)
                
            self.result_label.text = f"{amount:.2f} {from_cur} = {final_amount:.2f} {to_cur}"
            
        except ValueError:
            self.result_label.text = "Enter a valid number"

if __name__ == '__main__':
    ConverterApp().run()
