# Proyecto Monkey-HandVision

## Descripción:
Aplicación de escritorio en Python que captura vídeo desde la webcam, detecta landmarks de la mano (MediaPipe) y cambia elementos gráficos en la GUI según la posición/gesto.

## Requisitos:
- Python 3.9+
- Instalar dependencias: `pip install -r requirements.txt`

## Ejecución:
1. Crear un entorno virtual (recomendado).
2. `pip install -r requirements.txt`
3. `python src\app.py`

## Notas:
- Colocar imágenes personalizadas en `assets/` con nombres: `open.png`, `closed.png`, `left.png`, `right.png`, `up.png`, `down.png`. Si faltan, la app genera placeholders.
- Código modular: `src/video_capture.py`, `src/hand_detector.py`, `src/gestures.py`, `src/gui.py`