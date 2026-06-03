# 🚀 GUÍA DE EJECUCIÓN - SISTEMA DE RESERVA DE LIBROS

## 📋 RESUMEN EJECUTIVO

Sistema educativo Flask para enseñar a estudiantes por qué los agentes IA son necesarios.
El sistema requiere que los estudiantes llenen formularios complejos manualmente, demostrando
la tediosidad y propensión a errores de hacerlo sin automatización.

---

## ⚙️ REQUISITOS PREVIOS

✅ **Ya completados:**
- Python 3.12
- Virtual environment (.venv) con todas las dependencias
- Base de datos SQLite (biblioteca.db) con seed data
- 3 usuarios de prueba: admin, usuario, amaia
- 8 libros en catálogo
- 5 centros educativos

---

## 🏃 PASOS PARA EJECUTAR

### 1️⃣ Activar Virtual Environment
```bash
cd /home/iabd/Documentos/CJ/IABD/SAPA/UD07_IA_Agentica/UD07_Agentes_web_form
source .venv/bin/activate
```

### 2️⃣ Iniciar el Servidor Flask
```bash
python run.py
```

Deberías ver:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Debugger is active!
```

### 3️⃣ Acceder a la Aplicación
Abre tu navegador en: **http://127.0.0.1:5000**

---

## 👤 CREDENCIALES DE PRUEBA

### Usuario Regular
- **Usuario:** usuario
- **Contraseña:** usuario123

### Usuario Admin
- **Usuario:** admin
- **Contraseña:** admin123

### Otro Usuario
- **Usuario:** amaia
- **Contraseña:** amaia

---

## 📊 FLUJO DE DEMOSTRACIÓN

### Para Estudiantes (Usuario Regular)

1. **Login**: Inicia sesión con `usuario` / `usuario123`
2. **Catálogo**: Ve el catálogo de 8 libros
   - ✓ NO verán IDs técnicos
   - ✓ Solo verán: Título, Autor, Año de Publicación
3. **Agregar al Carrito**: Selecciona 2-3 libros
4. **Ver Carrito**: Visualiza el formulario de 5 secciones
5. **Llenar Formulario**:
   - Sección 1: Datos personales (teléfono, dirección, etc.)
   - Sección 2: Información de la escuela (entidad, profesor)
   - Sección 3: **POR CADA LIBRO** detalles complejos:
     - Propósito de uso (dropdown)
     - Tiempo de uso (dropdown)
     - Justificación de 20+ caracteres (textarea)
     - Capítulos específicos (opcional)
   - Sección 4: Notas adicionales
   - Sección 5: Aceptar términos
6. **Enviar**: Crear reserva
7. **Validación**: Recibir confirmación o mensajes de error

### Para Administrador (Admin)

1. **Login**: Inicia sesión con `admin` / `admin123`
2. **Admin Panel - Libros**: Gestionar catálogo
   - Agregar nuevos libros
   - Editar libros existentes
   - Eliminar libros
3. **Admin Panel - Reservas**: Ver todas las reservas
   - Información completa del usuario
   - Datos de la entidad/escuela
   - Detalles detallados por cada libro
   - Confirmación de reservas pendientes

---

## 🎯 PUNTOS CLAVE PARA LA LECCIÓN

### La Complejidad Visible

El formulario demuestra:

1. **Múltiples Secciones**
   - Información personal (7 campos)
   - Información de entidad (3 campos)
   - Por cada libro 4 campos + 1 opcional
   - Notas generales
   - Términos de aceptación

2. **Validaciones Estrictas**
   - Teléfono: mínimo 7 dígitos
   - Dirección: mínimo 10 caracteres
   - Código postal: exactamente 5 dígitos
   - Email: formato válido
   - Justificación: mínimo 20 caracteres

3. **Información Repetitiva**
   - Los datos del profesor se repiten por cada libro
   - Grado/curso se repite
   - Información personal se repite
   - Propósito se selecciona para cada libro

4. **Propensión a Errores Humanos**
   - Fácil olvidar campos
   - Fácil escribir formato incorrecto
   - Fácil escribir información incompleta
   - Fácil equivocarse en caracteres mínimos

### Por Qué Necesitan Agentes IA

Un agente IA podría:
1. **Extraer datos automáticamente** del calendario/base de datos
2. **Llenar campos repetitivos** sin intervención humana
3. **Validar datos** antes de enviar
4. **Sugerir valores** basados en contexto
5. **Reducir errores** a casi cero
6. **Ahorrar tiempo** significativamente

---

## 🧪 PRUEBAS AUTOMÁTICAS

### Verificar Integridad del Sistema
```bash
python test/test_flow.py
```

Mostrará:
- ✓ 3 usuarios disponibles
- ✓ 8 libros en catálogo
- ✓ 5 centros educativos
- ✓ Estructura de modelo validada
- ✓ Sistema listo para crear reservas

---

## 📁 ESTRUCTURA DE ARCHIVOS IMPORTANTES

```
app/
  models.py         ← Modelos de datos (User, Book, BookReservation)
  routes.py         ← Rutas y validaciones (lógica principal)
  templates/
    cart.html       ← Formulario de 5 secciones (CORREGIDO)
    books.html      ← Catálogo (sin IDs)
    admin_reservations.html  ← Panel admin
```

---

## 🔧 TROUBLESHOOTING

### Error: "Address already in use"
```bash
pkill -9 -f "python run.py"
# Esperar 2 segundos
python run.py
```

### Error: "ModuleNotFoundError"
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### Error: "Database locked"
```bash
rm biblioteca.db
python seed.py
python run.py
```

### Error en formulario (Jinja2)
✅ **YA CORREGIDO**: enumerate → loop.index

---

## 📱 ACCESOS RÁPIDOS

| Recurso | URL | Notas |
|---------|-----|-------|
| Inicio | http://127.0.0.1:5000 | Público |
| Login | http://127.0.0.1:5000/auth/login | Público |
| Catálogo | http://127.0.0.1:5000/books | Requiere login |
| Carrito | http://127.0.0.1:5000/cart | Requiere login |
| Dashboard | http://127.0.0.1:5000/dashboard | Requiere login |
| Admin Books | http://127.0.0.1:5000/admin/books | Admin only |
| Admin Reservas | http://127.0.0.1:5000/admin/reservations | Admin only |

---

## 📊 DATOS DISPONIBLES

### Libros de Prueba (8)
1. **El Quijote** - Miguel de Cervantes (1605) - 1152 págs
2. **One Hundred Years of Solitude** - Gabriel García Márquez (1967)
3. **The Great Gatsby** - F. Scott Fitzgerald (1925)
4. **Sherlock Holmes Stories** - Arthur Conan Doyle (1892)
5. **La Metamorfosis** - Franz Kafka (1915)
6. **Orgullo y Prejuicio** - Jane Austen (1813)
7. **El Principito** - Antoine de Saint-Exupéry (1943)
8. **Twenty Thousand Leagues** - Jules Verne (1870)

### Centros Educativos (5)
- Centro Escolar La Paz
- Instituto Técnico Superior
- Escuela Primaria Infantil Arcoíris
- Colegio San José
- Universidad Politécnica Regional

---

## 🎓 LECCIÓN SUGERIDA

### Fase 1: Demostración Manual (30 minutos)
1. Mostrar la aplicación
2. Intentar llenar el formulario manualmente
3. Contar errores y tiempo empleado
4. Demostrar propensión a errores

### Fase 2: Discusión (20 minutos)
1. ¿Cuánto tiempo tomó?
2. ¿Cuántos errores?
3. ¿Qué hubiera pasado con 100 reservas?
4. ¿Cómo podría automatizarse?

### Fase 3: Introducción a Agentes (30 minutos)
1. Explicar qué es un agente IA
2. Mostrar cómo un agente podría llenar el formulario
3. Demostrar velocidad y precisión
4. Discutir implicaciones

---

## ✨ CARACTERÍSTICAS DEL SISTEMA

✅ **Backend**
- Flask framework
- SQLAlchemy ORM
- Flask-Login para autenticación
- SQLite database
- Validaciones estrictas

✅ **Frontend**
- Formularios HTML5
- JavaScript para validación en cliente
- Contador de caracteres en tiempo real
- Indicadores visuales
- Navegación intuitiva

✅ **Base de Datos**
- Relaciones completas
- Integridad referencial
- Cascada de borrado
- Timestamps automáticos

✅ **Seguridad**
- Hasheo de contraseñas
- CSRF protección
- SQL injection prevention
- Validación de input

---

## 📞 SOPORTE

Si encuentra problemas:

1. Revise CONTENIDO_REVISION.md
2. Ejecute `python test/test_flow.py` para diagnosticar
3. Revise los logs de Flask
4. Verificar que puerto 5000 está libre

---

**Última actualización:** 17 de enero de 2026
**Estado:** ✅ Listo para producción educativa
**Versión:** 1.0 - Completado
