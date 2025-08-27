from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
import random

# Tela 1 - Boas-Vindas
class TelaBoasVindas(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', spacing=10, padding=20)

        self.label = Label(text="Digite seu nome:")
        layout.add_widget(self.label)

        self.nome_input = TextInput(multiline=False)
        layout.add_widget(self.nome_input)

        self.btn_continuar = Button(text="Continuar")
        self.btn_continuar.bind(on_press=self.ir_para_sugestao)
        layout.add_widget(self.btn_continuar)

        self.add_widget(layout)

    def ir_para_sugestao(self, instance):
        nome = self.nome_input.text.strip()
        if nome == "":
            nome = "Usuário"
        self.manager.get_screen("sugestao").atualizar_nome(nome)
        self.manager.current = "sugestao"

# Tela 2 - Sugestão de Filmes
class TelaSugestao(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', spacing=10, padding=20)

        self.label_boas_vindas = Label(text="Olá!")
        layout.add_widget(self.label_boas_vindas)

        self.spinner = Spinner(
            text="Escolha um gênero",
            values=("Ação", "Comédia", "Animação")
        )
        layout.add_widget(self.spinner)

        self.btn_sugerir = Button(text="Sugerir Filme")
        self.btn_sugerir.bind(on_press=self.sugerir_filme)
        layout.add_widget(self.btn_sugerir)

        self.label_filme = Label(text="")
        layout.add_widget(self.label_filme)

        self.add_widget(layout)

        # Dicionário com filmes por gênero
        self.filmes = {
            "Ação": ["John Wick", "Velozes e Furiosos", "Mad Max", "Gladiador"],
            "Comédia": ["As Branquelas", "Gente Grande", "Se Beber Não Case", "Minha Mãe é uma Peça"],
            "Animação": ["Toy Story", "Shrek", "Procurando Nemo", "Divertida Mente"]
        }

    def atualizar_nome(self, nome):
        self.label_boas_vindas.text = f"Bem-vindo(a), {nome}!"

    def sugerir_filme(self, instance):
        genero = self.spinner.text
        if genero in self.filmes:
            filme = random.choice(self.filmes[genero])
            self.label_filme.text = f"🎬 Filme sugerido: {filme}"
        else:
            self.label_filme.text = "Escolha um gênero primeiro."

# Gerenciador de Telas
class Gerenciador(ScreenManager):
    pass

# App Principal
class AppMultiTelas(App):
    def build(self):
        sm = Gerenciador()
        sm.add_widget(TelaBoasVindas(name="boasvindas"))
        sm.add_widget(TelaSugestao(name="sugestao"))
        return sm

if __name__ == "__main__":
    AppMultiTelas().run()
