"""
Modelos de la base de datos
"""
from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class Entity(db.Model):
    """Modelo de Entidad (Centro Escolar, Institución, etc)"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    entity_type = db.Column(db.String(100), nullable=False)  # Centro Escolar, Biblioteca, Universidad, etc
    address = db.Column(db.String(300), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    contact_person = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relaciones
    users = db.relationship('User', backref='entity', lazy=True)
    
    def __repr__(self):
        return f'<Entity {self.name}>'

class User(UserMixin, db.Model):
    """Modelo de usuario"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    full_name = db.Column(db.String(120), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    
    # Nuevos campos para reservas
    phone = db.Column(db.String(20))
    address = db.Column(db.String(300))
    city = db.Column(db.String(100))
    postal_code = db.Column(db.String(10))
    
    # Vinculación con entidad
    entity_id = db.Column(db.Integer, db.ForeignKey('entity.id'))
    
    # Relaciones
    reservations = db.relationship('BookReservation', backref='user', lazy=True)
    
    def set_password(self, password):
        """Hashear y guardar contraseña"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verificar contraseña"""
        return check_password_hash(self.password_hash, password)

class Book(db.Model):
    """Modelo de libro"""
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    author = db.Column(db.String(120), nullable=False)
    isbn = db.Column(db.String(13), unique=True, nullable=False)
    description = db.Column(db.Text)
    publication_date = db.Column(db.Integer)  # Año de publicación
    pages = db.Column(db.Integer)
    language = db.Column(db.String(50), default='Español')
    copies_available = db.Column(db.Integer, default=1)
    copies_total = db.Column(db.Integer, default=1)

class Rental(db.Model):
    """Modelo de préstamo"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    rental_date = db.Column(db.DateTime, nullable=False)
    return_date = db.Column(db.DateTime)
    due_date = db.Column(db.DateTime, nullable=False)

class BookReservation(db.Model):
    """Modelo de reserva de libros"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    reservation_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50), default='pending')  # pending, confirmed, cancelled
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    items = db.relationship('BookReservationItem', backref='reservation', lazy=True, cascade='all, delete-orphan')
    
    def get_total_items(self):
        """Obtener cantidad total de libros en la reserva"""
        return len(self.items)
    
    def get_books_titles(self):
        """Obtener títulos de libros en la reserva"""
        return [item.book.title for item in self.items]

class BookReservationItem(db.Model):
    """Modelo para cada libro en una reserva"""
    __tablename__ = 'book_reservation_item'
    
    id = db.Column(db.Integer, primary_key=True)
    reservation_id = db.Column(db.Integer, db.ForeignKey('book_reservation.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    quantity = db.Column(db.Integer, default=1)
    
    # Campos de registro detallado
    reason_for_use = db.Column(db.Text, nullable=False)  # Justificación de uso
    intended_use = db.Column(db.String(200), nullable=False)  # Propósito (estudio, referencia, lectura, etc)
    expected_usage_time = db.Column(db.String(100))  # Cuánto tiempo lo usarán
    specific_chapters = db.Column(db.Text)  # Capítulos específicos que necesitan
    student_grade = db.Column(db.String(50))  # Grado/curso del estudiante
    teacher_name = db.Column(db.String(120))  # Profesor responsable
    teacher_email = db.Column(db.String(120))  # Email del profesor
    isbn_provided = db.Column(db.String(17))  # ISBN introducido por el alumno para verificación
    
    # Relación con Book
    book = db.relationship('Book', backref='reservation_items')
    
    def __repr__(self):
        return f'<BookReservationItem {self.book.title}>'

@login_manager.user_loader
def load_user(user_id):
    """Cargar usuario por ID para Flask-Login"""
    return User.query.get(int(user_id))
