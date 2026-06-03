# 🧪 Test Suite - Sistema de Reserva de Libros

Este directorio contiene los scripts de prueba para validar el funcionamiento del sistema de reserva de libros.

## Archivos de Test

### `test_flow.py`
Script que verifica la integridad completa del sistema:
- ✓ Conexión a la base de datos
- ✓ Usuarios de prueba disponibles
- ✓ Libros en catálogo
- ✓ Centros/Entidades configuradas
- ✓ Estructura de modelos validada

**Ejecución:**
```bash
# Desde el directorio raíz del proyecto
python test/test_flow.py
```

### `test_complex_form.py`
Script que verifica el flujo completo de reserva incluyendo el formulario complejo:
- ✓ Login de usuario
- ✓ Catálogo de libros
- ✓ Agregar libros al carrito
- ✓ Completar formulario con 5 secciones
- ✓ Envío de reserva
- ✓ Validación de datos

**Ejecución:**
```bash
# Desde el directorio raíz del proyecto
# (Requiere que el servidor Flask esté ejecutándose en http://127.0.0.1:5000)
python test/test_complex_form.py
```

## Requisitos Previos

1. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Inicializar la base de datos:**
   ```bash
   python seed.py
   ```

3. **Para test_complex_form.py:** Ejecutar el servidor Flask en otra terminal:
   ```bash
   python run.py
   ```

## Ejecución Completa

Ejecutar todos los tests en orden:
```bash
# Terminal 1: Iniciar servidor
python run.py

# Terminal 2: Ejecutar pruebas
python test/test_flow.py
python test/test_complex_form.py
```

## Información de Contacto

Para reportar problemas con los tests, revise:
- [CONTENIDO_REVISION.md](../docs/CONTENIDO_REVISION.md)
- [GUIA_EJECUCION.md](../docs/GUIA_EJECUCION.md)
- [TEST_CHECKLIST.md](../docs/TEST_CHECKLIST.md)
