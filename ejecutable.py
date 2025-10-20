import os
import sys
import traceback

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.join(root, "src")
    if src_dir not in sys.path:
        sys.path.insert(0, src_dir)
    # Asegurar que el cwd es la raíz del proyecto (útil para paths relativos a assets)
    os.chdir(root)
    try:
        # importará src/app.py y ejecutará su main()
        from app import main as app_main
    except Exception:
        print("Error al importar app.py:")
        traceback.print_exc()
        sys.exit(1)

    try:
        app_main()
    except Exception:
        print("Error al ejecutar la aplicación:")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
