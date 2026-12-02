import sys


from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)


app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Registro de Socios")
ventana.resize(750, 650)


contenedor = QWidget()
columna = QVBoxLayout()


lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)


txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese la cédula")
txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre completo")


txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)

#tipo de cuenta
cbx_cuenta = QComboBox()
cbx_cuenta.addItems(["Ahorros", "Corriente"])


chk_terminos = QCheckBox("Acepto los términos y condiciones")


rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
fila_genero = QHBoxLayout()
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)


formulario = QFormLayout()
formulario.addRow("Cédula:", txt_cedula)
formulario.addRow("Nombre:", txt_nombre)
formulario.addRow("Dirección:", txt_direccion)
formulario.addRow("Tipo de cuenta:", cbx_cuenta)
formulario.addRow("Género:", fila_genero)
formulario.addRow(chk_terminos)
columna.addLayout(formulario)


btn_guardar = QPushButton("Guardar")
btn_limpiar = QPushButton("Limpiar")
fila_botones = QHBoxLayout()
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
columna.addLayout(fila_botones)


tabla = QTableWidget(0, 5)
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Dirección", "Tipo de cuenta", "Género"])
columna.addWidget(tabla)



def guardar_socio():
    cedula = txt_cedula.text().strip()
    nombre = txt_nombre.text().strip()
    direccion = txt_direccion.toPlainText().strip()
    cuenta = cbx_cuenta.currentText()

    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = ""

    if cedula == "" or nombre == "":
        QMessageBox.warning(ventana, "Error", "La cédula y el nombre son obligatorios.")
        return
    if genero == "":
        QMessageBox.warning(ventana, "Error", "Seleccione el género.")
        return
    if not chk_terminos.isChecked():
        QMessageBox.warning(ventana, "Error", "Debe aceptar los términos y condiciones.")
        return

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(direccion))
    tabla.setItem(fila, 3, QTableWidgetItem(cuenta))
    tabla.setItem(fila, 4, QTableWidgetItem(genero))

    QMessageBox.information(ventana, "Información", "Socio guardado correctamente.")
    limpiar_formulario()



def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    cbx_cuenta.setCurrentIndex(0)
    chk_terminos.setChecked(False)


    for rb in (rb_masculino, rb_femenino):
        rb.setAutoExclusive(False)
        rb.setChecked(False)
        rb.setAutoExclusive(True)



btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)


contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())