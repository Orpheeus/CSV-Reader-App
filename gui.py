import tkinter as tk
from tkinter import filedialog, messagebox
from functions_csv import procesar_csv # Importamos la funcion que hicimos arriba

class LogReaderApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("450x200")
        self.ruta_csv = None

        # Boton para seleccionar CSV
        self.btn_seleccionar = tk.Button(root, text="Seleccionar CSV", command=self.seleccionar_archivo)
        self.btn_seleccionar.pack(pady=10)

        # Etiqueta para mostrar archivo seleccionado
        self.lbl_archivo = tk.Label(root, text="Ningun archivo seleccionado")
        self.lbl_archivo.pack(pady=10)

        # Boton para procesar
        self.btn_procesar = tk.Button(root, text="Procesar CSV", command=self.procesar)
        self.btn_procesar.pack(pady=10)

        # Etiqueta para mostrar resumen
        self.lbl_resumen = tk.Label(root, text="")
        self.lbl_resumen.pack(pady=5)

    def seleccionar_archivo(self):
        self.ruta_csv = filedialog.askopenfilename(
            title="Selecciona el archivo CSV",
            filetypes=[("Archivos CSV", "*.csv")]
        )
        if self.ruta_csv:
            self.lbl_archivo.config(text=self.ruta_csv)
        else:
            self.lbl_archivo.config(text="Ningun archivo seleccionado")
        
    def procesar(self):
        if not self.ruta_csv:
            messagebox.showwarning("Atencion", "Debes seleccionar un archivo CSV Primero")
            return
        try:
            fallos, instalados = procesar_csv(self.ruta_csv)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        
        resumen = f"Reportes generados:\n- Fallidos: {len(fallos)}\n- Instalados: {len(instalados)}"
        self.lbl_resumen.config(text=resumen)
        messagebox.showinfo("Exito", "Procesamiento completado correctamente!")

if __name__ == "__main__":
    root = tk.Tk()
    app = LogReaderApp(root)
    root.mainloop()