📊 Power BI Theme Generator
📌 Descripción

Script en Python que genera automáticamente una paleta de colores para Power BI a partir de un color base y la aplica directamente en un archivo .json de tema.

¿Cómo funciona?

Flujo del proyecto:

Color base → Generación de paleta → Actualización de theme.json

🧱 Archivos principales
1. colors_set.py
Contiene la lógica para generar variaciones de color (tonos más claros).
2. main.py
Ejecuta el proceso:
define el color base
genera la paleta
actualiza automáticamente el JSON
3. theme_estandar.json
Archivo de tema de Power BI donde se actualiza la propiedad:

"dataColors": [ ... ]

🚀 Uso
1. Definir color base en main.py:
base_color = "#001a41"
2. Ejecutar:
python main.py
3. Importar el JSON en Power BI:
Vista → Temas → Examinar temas

🎯 Beneficios
Automatiza la configuración de colores
Asegura consistencia visual
Reduce trabajo manual en dashboards