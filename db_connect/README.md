# db_connect

Pequeño módulo para probar conexión a MySQL desde esta máquina.

Pasos:

1. Copia `.env.example` a `.env` y completa las credenciales.

2. Crear entorno virtual e instalar dependencias:

```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. Ejecutar la comprobación de conexión:

```bash
python connect.py
```

Si quieres que pruebe la conexión desde aquí, pega las credenciales (o permite guardarlas en `.env`) y las ejecutaré.
