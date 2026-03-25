import sys #ma lasa sa interactionez cu sistemul de operare - ex inchid programul sau citesc arg
from PyQt5 import uic 
from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog
# uic ma lasa sa incarc fis .ui, si a doua linie e necesar ca sa mearga PyQt plus alte chestii


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi("tema-main.ui", self) # incarca fis meu .ui si mi-l pune in self, adica in fereastra asta

        self.pushButtonBrowse.clicked.connect(self.browse_file) # aici efectiv sunt butoanele :cand apas pe "Browse", se apeleaza functia browse_file samd
        self.pushButtonConvert.clicked.connect(self.convert_to_html)
        self.pushButtonSend.clicked.connect(self.send_to_c) # clicked.connect e cum legam un buton de o functie

    def browse_file(self): # asta e functia pentru butonul meu "Browse"
        file_name, _ = QFileDialog.getOpenFileName(self, "Select file") # deschide o fereastra pentru a selecta un fisier pe care il vreau; file_name primeste calea completa catre fisierul selectat
        if file_name: # daca file_name nu e gol atunci -> pune calea fis in caseta aia de text de unde citim calea
            self.lineEditFilePath.setText(file_name)

    def convert_to_html(self):
        path = self.lineEditFilePath.text() # ia calea fis din caseta text

        if not path: # daca nu s-a introdus nimic atunci "error" si opreste functia -> return
            self.textEditResult.setText("Introdu calea fișierului!")
            return

        try:
            with open(path, "r", encoding="utf-8") as f: # citeste tot continutul intr-o var content
                content = f.read()

            lines = content.split("\n") # sparge textul in linii ca sa am fiecare rand separat intr-o lista

            html = f"<h1>{lines[0]}</h1>\n" # prima linie devine titlu mare

            for line in lines[1:]:
                if line.strip(): # elimina spatiile goale
                    html += f"<p>{line}</p>\n" # daca linia nu e goala, o pune intr-un paragraf html <p>

            self.textEditResult.setText(html) # pune rez html in zona unde vedem textul

        except Exception as e:
            self.textEditResult.setText(f"Eroare: {str(e)}") # eroare in cazul in care fis nu exista

    def send_to_c(self):
        html = self.textEditResult.toPlainText() # ia textul din zona textedit

        if not html:
            self.textEditResult.setText("Nu există conținut de trimis!")
            return # daca e gol da eroare si opreste funtia - return

        print("Trimis către C:\n", html) # baga in html mesajul asta

        self.textEditResult.append("\n[Trimis către programul C]") # pune in zona textului ca mesajul s-a trimis

app = QApplication(sys.argv) # astea vad mai tarxiu ce fac - idk what are these :D 
window = MainWindow()
window.show()
sys.exit(app.exec_())