"""
Rutas de la aplicación
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User, Book, Entity, BookReservation, BookReservationItem
from datetime import datetime
import re

# Blueprints
main_bp = Blueprint('main', __name__)
auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# Rutas principales
@main_bp.route('/')
def index():
    """Página principal"""
    books = Book.query.all()
    return render_template('index.html', books=books)

@main_bp.route('/books')
def books():
    """Listar libros con opción de reservar"""
    books = Book.query.all()
    # Obtener carrito de la sesión
    cart = session.get('cart', [])
    return render_template('books.html', books=books, cart_count=len(cart))

@main_bp.route('/admin/books')
@login_required
def admin_books():
    """Página de administración de libros"""
    if not current_user.is_admin:
        flash('No tienes permiso para acceder a esta página', 'error')
        return redirect(url_for('main.index'))
    books = Book.query.all()
    return render_template('admin_books.html', books=books)

@main_bp.route('/admin/book/add', methods=['GET', 'POST'])
@login_required
def add_book():
    """Agregar nuevo libro"""
    if not current_user.is_admin:
        flash('No tienes permiso para agregar libros', 'error')
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        isbn = request.form.get('isbn')
        description = request.form.get('description')
        copies_total = request.form.get('copies_total', 1)
        
        if not title or not author or not isbn:
            flash('Por favor completa todos los campos requeridos', 'error')
            return redirect(url_for('main.add_book'))
        
        if Book.query.filter_by(isbn=isbn).first():
            flash('Ya existe un libro con ese ISBN', 'error')
            return redirect(url_for('main.add_book'))
        
        book = Book(
            title=title,
            author=author,
            isbn=isbn,
            description=description,
            copies_total=int(copies_total),
            copies_available=int(copies_total)
        )
        db.session.add(book)
        db.session.commit()
        
        flash(f'Libro "{title}" agregado correctamente', 'success')
        return redirect(url_for('main.admin_books'))
    
    return render_template('add_book.html')

@main_bp.route('/admin/book/edit/<int:book_id>', methods=['GET', 'POST'])
@login_required
def edit_book(book_id):
    """Editar libro"""
    if not current_user.is_admin:
        flash('No tienes permiso para editar libros', 'error')
        return redirect(url_for('main.index'))
    
    book = Book.query.get_or_404(book_id)
    
    if request.method == 'POST':
        book.title = request.form.get('title')
        book.author = request.form.get('author')
        book.description = request.form.get('description')
        book.copies_available = int(request.form.get('copies_available', 1))
        book.copies_total = int(request.form.get('copies_total', 1))
        
        db.session.commit()
        flash(f'Libro "{book.title}" actualizado correctamente', 'success')
        return redirect(url_for('main.admin_books'))
    
    return render_template('edit_book.html', book=book)

@main_bp.route('/delete_book/<int:book_id>', methods=['POST'])
@login_required
def delete_book(book_id):
    """Eliminar libro"""
    if not current_user.is_admin:
        flash('No tienes permiso para eliminar libros', 'error')
        return redirect(url_for('main.index'))
    
    book = Book.query.get_or_404(book_id)
    title = book.title
    db.session.delete(book)
    db.session.commit()
    
    flash(f'Libro "{title}" eliminado correctamente', 'success')
    return redirect(url_for('main.admin_books'))

# ========== RUTAS DE CARRITO Y RESERVAS ==========

@main_bp.route('/cart/add/<int:book_id>', methods=['POST'])
@login_required
def add_to_cart(book_id):
    """Agregar libro al carrito"""
    book = Book.query.get_or_404(book_id)
    
    if book.copies_available <= 0:
        flash(f'"{book.title}" no está disponible', 'error')
        return redirect(url_for('main.books'))
    
    # Inicializar carrito en sesión
    if 'cart' not in session:
        session['cart'] = []
    
    # Buscar si el libro ya está en el carrito
    cart = session['cart']
    item_found = False
    
    for item in cart:
        if item['id'] == book_id:
            item['quantity'] += 1
            item_found = True
            break
    
    # Si no está, agregarlo
    if not item_found:
        cart.append({
            'id': book_id,
            'title': book.title,
            'author': book.author,
            'quantity': 1
        })
    
    session['cart'] = cart
    session.modified = True
    
    flash(f'"{book.title}" agregado al carrito', 'success')
    return redirect(url_for('main.books'))

@main_bp.route('/cart')
@login_required
def view_cart():
    """Ver carrito de reservas"""
    cart = session.get('cart', [])
    
    # Obtener información completa de los libros
    books_in_cart = []
    for item in cart:
        book = Book.query.get(item['id'])
        if book:
            books_in_cart.append({
                'id': book.id,
                'title': book.title,
                'author': book.author,
                'quantity': item['quantity'],
                'copies_available': book.copies_available
            })
    
    # Obtener entidades para el formulario
    entities = Entity.query.all()
    
    return render_template('cart.html', books=books_in_cart, entities=entities)

@main_bp.route('/cart/remove/<int:book_id>')
@login_required
def remove_from_cart(book_id):
    """Remover libro del carrito"""
    cart = session.get('cart', [])
    session['cart'] = [item for item in cart if item['id'] != book_id]
    session.modified = True
    
    flash('Libro removido del carrito', 'info')
    return redirect(url_for('main.view_cart'))

@main_bp.route('/cart/clear')
@login_required
def clear_cart():
    """Limpiar carrito"""
    session['cart'] = []
    session.modified = True
    
    flash('Carrito vaciado', 'info')
    return redirect(url_for('main.view_cart'))

@main_bp.route('/reserve', methods=['POST'])
@login_required
def create_reservation():
    """Crear reserva con los libros del carrito con información detallada"""
    cart = session.get('cart', [])
    
    if not cart:
        flash('El carrito está vacío', 'error')
        return redirect(url_for('main.view_cart'))
    
    # Obtener datos globales del formulario
    phone = request.form.get('phone', '').strip()
    address = request.form.get('address', '').strip()
    city = request.form.get('city', '').strip()
    postal_code = request.form.get('postal_code', '').strip()
    entity_id = request.form.get('entity_id', '').strip()
    student_grade = request.form.get('student_grade', '').strip()
    teacher_name = request.form.get('teacher_name', '').strip()
    teacher_email = request.form.get('teacher_email', '').strip()
    notes = request.form.get('notes', '').strip()
    terms_agreed = request.form.get('terms_agreed', '').strip()
    
    # Validar que hay datos requeridos
    if not all([phone, address, city, entity_id, student_grade, teacher_name, teacher_email, terms_agreed]):
        flash('Por favor completa todos los campos requeridos', 'error')
        return redirect(url_for('main.view_cart'))
    
    # Validar teléfono (al menos 7 caracteres, sin espacios al inicio/final)
    if len(phone) < 7:
        flash('El teléfono debe tener al menos 7 dígitos', 'error')
        return redirect(url_for('main.view_cart'))
    
    # Validar dirección (mínimo 10 caracteres)
    if len(address) < 10:
        flash('La dirección debe tener al menos 10 caracteres', 'error')
        return redirect(url_for('main.view_cart'))
    
    # Validar ciudad (mínimo 3 caracteres)
    if len(city) < 3:
        flash('La ciudad debe tener al menos 3 caracteres', 'error')
        return redirect(url_for('main.view_cart'))
    
    # Validar código postal (5 dígitos exactos si se proporciona)
    if postal_code:
        if not re.match(r'^\d{5}$', postal_code):
            flash('El código postal debe contener exactamente 5 dígitos', 'error')
            return redirect(url_for('main.view_cart'))
    
    # Validar email del profesor
    email_regex = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
    if not re.match(email_regex, teacher_email):
        flash('El email del profesor no es válido', 'error')
        return redirect(url_for('main.view_cart'))
    
    # Validar nombre del profesor (mínimo 5 caracteres)
    if len(teacher_name) < 5:
        flash('El nombre del profesor debe tener al menos 5 caracteres', 'error')
        return redirect(url_for('main.view_cart'))
    
    # Validar grado/curso (mínimo 3 caracteres)
    if len(student_grade) < 3:
        flash('El grado/curso debe tener al menos 3 caracteres', 'error')
        return redirect(url_for('main.view_cart'))
    
    # Validar que la entidad existe
    entity = Entity.query.get(int(entity_id))
    if not entity:
        flash('La entidad seleccionada no es válida', 'error')
        return redirect(url_for('main.view_cart'))
    
    # Actualizar datos del usuario
    current_user.phone = phone
    current_user.address = address
    current_user.city = city
    current_user.postal_code = postal_code
    current_user.entity_id = int(entity_id)
    db.session.commit()
    
    # Crear reserva
    reservation = BookReservation(
        user_id=current_user.id,
        status='pending',
        notes=notes
    )
    db.session.add(reservation)
    db.session.flush()  # Obtener el ID de la reserva
    
    # Agregar libros a la reserva con información detallada por libro
    for item in cart:
        book = Book.query.get(item['id'])
        if not book:
            flash(f'No se encontró el libro con ID {item["id"]}', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        if book.copies_available < item['quantity']:
            flash(f'No hay suficientes copias de "{book.title}"', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        # Obtener datos específicos de este libro del formulario
        intended_use = request.form.get(f'intended_use_{book.id}', '').strip()
        expected_usage_time = request.form.get(f'expected_usage_time_{book.id}', '').strip()
        reason = request.form.get(f'reason_{book.id}', '').strip()
        chapters = request.form.get(f'chapters_{book.id}', '').strip()
        isbn_provided = request.form.get(f'isbn_{book.id}', '').strip()
        
        # Validar ISBN proporcionado
        if not isbn_provided:
            flash(f'Por favor proporciona el ISBN para "{book.title}"', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        # Normalizar ISBN (remover guiones para comparación)
        isbn_provided_normalized = isbn_provided.replace('-', '')
        isbn_book_normalized = book.isbn.replace('-', '')
        
        # Validar que el ISBN coincida
        if isbn_provided_normalized != isbn_book_normalized:
            flash(f'El ISBN proporcionado para "{book.title}" ({isbn_provided}) no coincide con el del sistema ({book.isbn}). Por favor verifica el ISBN.', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        # Validar campos requeridos por libro
        if not intended_use:
            flash(f'Por favor selecciona un propósito de uso para "{book.title}"', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        if not expected_usage_time:
            flash(f'Por favor selecciona un tiempo de uso para "{book.title}"', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        if not reason:
            flash(f'Por favor proporciona una justificación para "{book.title}"', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        # Validar razón mínima de 20 caracteres
        if len(reason) < 20:
            flash(f'La justificación para "{book.title}" debe tener al menos 20 caracteres (actualmente: {len(reason)})', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        # Validar valores válidos para dropdowns
        valid_uses = ['estudio', 'lectura_obligatoria', 'referencia', 'lectura_libre', 'proyecto']
        if intended_use not in valid_uses:
            flash(f'El propósito de uso para "{book.title}" no es válido', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        valid_times = ['1_semana', '2_semanas', '1_mes', '2_meses', 'trimestre']
        if expected_usage_time not in valid_times:
            flash(f'El tiempo de uso para "{book.title}" no es válido', 'error')
            db.session.rollback()
            return redirect(url_for('main.view_cart'))
        
        # Crear item de reserva con todos los detalles
        res_item = BookReservationItem(
            reservation_id=reservation.id,
            book_id=book.id,
            quantity=item['quantity'],
            reason_for_use=reason,
            intended_use=intended_use,
            expected_usage_time=expected_usage_time,
            specific_chapters=chapters,
            student_grade=student_grade,
            teacher_name=teacher_name,
            teacher_email=teacher_email,
            isbn_provided=isbn_provided
        )
        db.session.add(res_item)
        
        # Descontar copias disponibles
        book.copies_available -= item['quantity']
    
    db.session.commit()
    
    # Limpiar carrito
    session['cart'] = []
    session.modified = True
    
    flash('¡Reserva creada correctamente! Te contactaremos pronto.', 'success')
    return redirect(url_for('main.dashboard'))

@main_bp.route('/reservations')
@login_required
def my_reservations():
    """Ver mis reservas"""
    reservations = BookReservation.query.filter_by(user_id=current_user.id).all()
    return render_template('my_reservations.html', reservations=reservations)

@main_bp.route('/admin/reservations')
@login_required
def admin_reservations():
    """Ver todas las reservas (solo admin)"""
    if not current_user.is_admin:
        flash('No tienes permiso para acceder a esta página', 'error')
        return redirect(url_for('main.index'))
    
    reservations = BookReservation.query.all()
    return render_template('admin_reservations.html', reservations=reservations)

@main_bp.route('/admin/reservation/<int:reservation_id>/confirm', methods=['POST'])
@login_required
def confirm_reservation(reservation_id):
    """Confirmar una reserva (solo admin)"""
    if not current_user.is_admin:
        flash('No tienes permiso', 'error')
        return redirect(url_for('main.index'))
    
    reservation = BookReservation.query.get_or_404(reservation_id)
    reservation.status = 'confirmed'
    db.session.commit()
    
    flash('Reserva confirmada', 'success')
    return redirect(url_for('main.admin_reservations'))

@main_bp.route('/dashboard')
@login_required
def dashboard():
    """Dashboard del usuario"""
    return render_template('dashboard.html', user=current_user)

# Rutas de autenticación
@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Registrar nuevo usuario"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        full_name = request.form.get('full_name')
        password = request.form.get('password')
        confirm = request.form.get('confirm_password')
        
        if password != confirm:
            flash('Las contraseñas no coinciden', 'error')
            return redirect(url_for('auth.register'))
        
        if User.query.filter_by(username=username).first():
            flash('El usuario ya existe', 'error')
            return redirect(url_for('auth.register'))
        
        user = User(username=username, email=email, full_name=full_name)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('Registro exitoso. Por favor inicia sesión.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Iniciar sesión"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            flash('¡Bienvenido!', 'success')
            return redirect(url_for('main.dashboard'))
        
        flash('Usuario o contraseña inválidos', 'error')
    
    return render_template('login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    """Cerrar sesión"""
    logout_user()
    flash('Sesión cerrada', 'info')
    return redirect(url_for('main.index'))
