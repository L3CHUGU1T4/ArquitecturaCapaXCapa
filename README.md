# KOPEPOD

Aplicación de consola (**Python**) para consultas estadísticas sobre una base de datos de **accidentes** en **MySQL**, con arquitectura en cuatro módulos (presentación, negocios, persistencia con **OpenAI**, base de datos) y orquestación en `main.py`.

**Repositorio:** [https://github.com/L3CHUGU1T4/ArquitecturaCapaXCapa](https://github.com/L3CHUGU1T4/ArquitecturaCapaXCapa)

```bash
git clone https://github.com/L3CHUGU1T4/ArquitecturaCapaXCapa.git
cd ArquitecturaCapaXCapa
```

---

## Demo en video (autoplay)

GitHub **no reproduce** video embebido con autoplay dentro del README. Para ver la demo con **autoplay** (YouTube, silenciado al inicio por política del navegador):

1. Edita [`docs/demo.html`](docs/demo.html) y sustituye `TU_VIDEO_ID` por el ID de tu video (los 11 caracteres de la URL `youtube.com/watch?v=...`).
2. Abre el archivo en tu navegador:
   - **macOS:** `open docs/demo.html`
   - **Windows:** doble clic en `docs/demo.html`
   - **Linux:** `xdg-open docs/demo.html`

Opcional: con **GitHub Pages** activado en el repo, la misma página quedaría en una URL pública (ruta típica: `https://l3chugu1t4.github.io/ArquitecturaCapaXCapa/docs/demo.html`).

---

## Requisitos

- Python 3.10+ (recomendado: conda, entorno `tc3005b` o el que uses)
- MySQL accesible con una base ya creada (p. ej. `accidentes` y tabla `accidentes_data`)
- Cuenta **OpenAI** y API key para generar SQL en persistencia

## Instalación

```bash
pip install -r requirements.txt
cp .env.example .env
# Edita .env: MYSQL_* y OPENAI_API_KEY
```

## Uso

```bash
python main.py completo
```

Opcional: `python main.py completo --quiet` (menos trazas en consola).

Variables útiles:

| Variable | Descripción |
|----------|-------------|
| `MYSQL_HOST`, `MYSQL_PORT` | Conexión MySQL |
| `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE` | Credenciales y base |
| `OPENAI_API_KEY`, `OPENAI_MODEL` | API del modelo |
| `KOPEPOD_NO_ANIM` | `1` para desactivar la intro animada en el menú |

## Informe (LaTeX)

```bash
cd reporte
pdflatex informe.tex
pdflatex informe.tex
```

Las figuras van en `reporte/figuras/*.png`. Los auxiliares de compilación (`.aux`, `.log`, …) están en `.gitignore`.

## Autor

**Leobardo de Jesús Carbajal** · Matrícula **A01772464**  
Tecnológico de Monterrey, Campus Toluca · TC3005B (M25-A2)

---

## Subir el código a GitHub (si el repo aún está vacío)

En la raíz del proyecto (después de `git clone` o copiando archivos aquí):

```bash
git init
git remote add origin https://github.com/L3CHUGU1T4/ArquitecturaCapaXCapa.git
git branch -M main
git add .
git status   # verifica que .env NO aparezca (debe estar ignorado)
git commit -m "Entrega KOPEPOD: CLI, capas, MySQL, OpenAI e informe"
git push -u origin main
```

Si `git remote` ya existe y apunta mal: `git remote remove origin` y vuelve a agregarlo con la URL de arriba.
