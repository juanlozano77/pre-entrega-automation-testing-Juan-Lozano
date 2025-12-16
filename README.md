# Pre-entrega – Automation Testing (Selenium + Pytest) – Juan Lozano

## Propósito del proyecto
Automatizar casos de prueba sobre **saucedemo.com** cumpliendo con:
- Validaciones claras y específicas por paso
- Tests **independientes** (la falla de uno no afecta al resto)
- Evidencias automáticas: **reporte HTML**, **screenshots en fallos** y **logs**

## Tecnologías utilizadas
- Python 3.10+
- Selenium WebDriver
- webdriver-manager (instala el driver automáticamente)
- Pytest
- pytest-html

## Estructura mínima
```
pre-entrega-automation-testing-Juan-Lozano/
├── tests/
│   └── ui/
│       ├── test_login.py
│       └── test_cart.py
├── utils/
│   └── logger.py
├── datos/                  # (si aplica)
├── reports/                # reportes HTML/XML
├── screenshots/            # capturas automáticas en fallos
├── logs/                   # logs de ejecución
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Instalación
1) Crear entorno virtual (opcional)
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate
```

2) Instalar dependencias
```bash
pip install -r requirements.txt
```

## Ejecución de pruebas
### Ejecutar todo
```bash
pytest -v --html=reports/reporte.html --self-contained-html
```

### Ejecutar en modo headless
```bash
pytest -v --headless --html=reports/reporte.html --self-contained-html
```

## Casos automatizados (mínimos de la consigna)
### 1) Login (UI)
- Navega a la página de login de saucedemo.com
- Ingresa credenciales válidas:
  - user: `standard_user`
  - pass: `secret_sauce`
- Valida:
  - URL contiene `/inventory.html`
  - Título: `Swag Labs`
  - Header: `Products`

Archivo: `tests/ui/test_login.py`

### 2) Carrito (UI)
- Agrega el **primer producto**
- Verifica que el contador del carrito se incremente (badge = `1`)
- Entra al carrito y valida que exista al menos 1 ítem

Archivo: `tests/ui/test_cart.py`

## Evidencias (fallos)
- **Screenshots automáticos**: se guardan en `screenshots/` cuando un test falla (hook `pytest_runtest_makereport` en `conftest.py`).
- **Logs**: se guardan en `logs/execution.log`.
- **Reporte HTML**: `reports/reporte.html`.

## Notas
- Los tests están diseñados para ser independientes: el test de carrito usa un fixture `logged_in_driver` que realiza login dentro del fixture.
