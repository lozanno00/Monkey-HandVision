import os
import sys

def main():
	# Añadir carpeta src al path para poder importar los módulos del proyecto
	root = os.path.dirname(os.path.abspath(__file__))
	src_dir = os.path.join(root, "src")
	if src_dir not in sys.path:
		sys.path.insert(0, src_dir)

	try:
		from app import main as app_main
	except Exception as e:
		print("Error al importar la aplicación:", e)
		raise

	# Ejecutar la aplicación desde src/app.py
	app_main()

if __name__ == "__main__":
	main()
