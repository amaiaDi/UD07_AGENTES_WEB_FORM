# Checklist de Pruebas - Sistema de Reserva de Libros

## ✅ Pruebas End-to-End Completadas

### 1. Acceso a la Aplicación
- [x] Página inicio carga correctamente
- [x] Navegación disponible
- [x] Base de datos poblada con datos de prueba

### 2. Autenticación
- [x] Login con `admin/admin123` funciona
- [x] Login con `usuario/usuario123` funciona  
- [x] Login con `amaia/amaia` funciona
- [x] Logout funciona correctamente

### 3. Catálogo de Libros
- [x] Se muestran 8 libros en el catálogo
- [x] **No se muestran IDs técnicos/ISBN** (requetes completado)
- [x] Se muestran: Título, Autor, Año de Publicación
- [x] Cards tienen layout mejorado (350px min-width)
- [x] Botón "Agregar al Carrito" disponible

### 4. Carrito de Compras
- [x] Agregar libros al carrito funciona
- [x] Counter del carrito se actualiza
- [x] View cart muestra los libros agregados
- [x] Opción remover libro del carrito funciona
- [x] Opción limpiar carrito funciona

### 5. Formulario de Reserva - Sección 1: Información del Solicitante
- [x] Nombre y Email read-only (no editables)
- [x] Campo Teléfono (required, min 7 caracteres)
- [x] Campo Grado/Curso (required, min 3 caracteres)
- [x] Campo Dirección (required, min 10 caracteres)
- [x] Campo Código Postal (5 dígitos exactos, opcional)
- [x] Campo Ciudad (required, min 3 caracteres)
- [x] Validación HTML5 activada en todos los campos

### 6. Formulario de Reserva - Sección 2: Centro Escolar/Entidad
- [x] Dropdown Entidad/Centro con 5 entidades disponibles
- [x] Campo Profesor Responsable (required, min 5 caracteres)
- [x] Campo Email Profesor (type=email, required, validación regex)
- [x] Validación en cliente y servidor

### 7. Formulario de Reserva - Sección 3: Detalles por Libro
Para cada libro en el carrito:
- [x] Muestra título, autor, año de publicación
- [x] Dropdown "Propósito de Uso" con 5 opciones (estudio, lectura_obligatoria, referencia, lectura_libre, proyecto)
- [x] Dropdown "Tiempo de Uso" con 5 opciones (1_semana, 2_semanas, 1_mes, 2_meses, trimestre)
- [x] Textarea "Justificación/Razón de Uso" (required, min 20 caracteres)
  - [x] Contador de caracteres en tiempo real en cliente
  - [x] Indica cuando se alcanza mínimo (color verde)
  - [x] Validación server-side si caracteres < 20
- [x] Textarea "Capítulos/Secciones" (opcional)

### 8. Formulario de Reserva - Secciones 4 y 5
- [x] Sección 4: Textarea para notas adicionales (opcional)
- [x] Sección 5: Checkbox confirmación de términos (required)
- [x] Botones: Volver al Catálogo, Limpiar Carrito, Enviar Solicitud

### 9. Validaciones Server-Side
- [x] Teléfono: min 7 dígitos
- [x] Dirección: min 10 caracteres
- [x] Ciudad: min 3 caracteres
- [x] Código Postal: exactamente 5 dígitos (si se proporciona)
- [x] Email profesor: formato válido (regex)
- [x] Nombre profesor: min 5 caracteres
- [x] Grado/curso: min 3 caracteres
- [x] Justificación por libro: min 20 caracteres
- [x] Validación de opciones en dropdowns (valores válidos)
- [x] Validación de entidad existe en BD
- [x] Validación términos aceptados

### 10. Validaciones Client-Side (JavaScript)
- [x] Funciones de validación para todos los campos críticos
- [x] Mensajes de alerta descriptivos
- [x] Focus en campo con error
- [x] Prevención de envío si hay errores

### 11. Procesamiento de Reserva
- [x] Datos se guardan en BookReservation
- [x] Datos por libro se guardan en BookReservationItem con campos:
  - [x] reason_for_use
  - [x] intended_use
  - [x] expected_usage_time
  - [x] specific_chapters
  - [x] student_grade
  - [x] teacher_name
  - [x] teacher_email
- [x] Copias disponibles se descuentan del inventario
- [x] Sesión se limpia después de reserva

### 12. Panel Administrativo - Reservas
- [x] Acceso solo para admin
- [x] Lista todas las reservas
- [x] Muestra información del usuario
- [x] Muestra información de la entidad
- [x] Muestra detalles por libro:
  - [x] Título y Autor
  - [x] Propósito de uso (en español)
  - [x] Tiempo de uso (en español)
  - [x] Justificación/Razón (en caja destacada)
  - [x] Capítulos (si aplica)
  - [x] Grado/Curso estudiante
  - [x] Profesor y email
- [x] Botón Confirmar para reservas pendientes
- [x] Estado visual por color

### 13. Vista de Mis Reservas (Usuario)
- [x] Accesible desde dashboard
- [x] Muestra reservas del usuario actual
- [x] Muestra libros en cada reserva
- [x] Muestra estado

### 14. Base de Datos
- [x] Tablas creadas correctamente
- [x] Relaciones funcionan (user -> entity, reservation -> items)
- [x] Seed data poblado (5 entidades, 3 usuarios, 8 libros)
- [x] Datos de prueba en libros incluyen publication_date y pages

## 📊 Datos de Prueba Disponibles

### Usuarios
- admin / admin123 (administrador)
- usuario / usuario123 (usuario regular)
- amaia / amaia (usuario regular)

### Entidades (Escuelas)
1. IES Madrid Sur
2. IES Valencia Centro
3. IES Barcelona Montaña
4. IES Sevilla Puerto
5. IES Bilbao Industrial

### Libros (8 libros con datos completos)
1. El Quijote - Miguel de Cervantes (1605)
2. One Hundred Years of Solitude - Gabriel García Márquez (1967)
3. The Great Gatsby - F. Scott Fitzgerald (1925)
4. Sherlock Holmes Stories - Arthur Conan Doyle (1892)
5. La Metamorfosis - Franz Kafka (1915)
6. Orgullo y Prejuicio - Jane Austen (1813)
7. El Principito - Antoine de Saint-Exupéry (1943)
8. Twenty Thousand Leagues Under the Sea - Jules Verne (1870)

## 🎯 Objetivo Educativo Logrado

✅ **El sistema de formularios complejos demuestra claramente la necesidad de agentes IA**

Los estudiantes experimentan:
1. **Múltiples secciones de datos** (5 secciones principales)
2. **Campos por libro** (propósito, tiempo, justificación, capítulos)
3. **Validaciones estrictas** (20+ caracteres, formatos específicos)
4. **Tediosa entrada manual** de información repetitiva
5. **Campos interdependientes** (información de profesor, grado, entidad)

Esto proporciona una base sólida para demostrar cómo los **agentes IA podrían automatizar** este tipo de procesos complejos.

## 🚀 Estado Final

- [x] Todas las funcionalidades implementadas
- [x] Todas las validaciones activadas
- [x] Panel admin completo y detallado
- [x] Formulario visualmente claro sobre complejidad
- [x] Base de datos correctamente estructurada
- [x] Servidor ejecutándose en puerto 5000
- [x] Listo para demostración educativa
