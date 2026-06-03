#!/usr/bin/env python
"""
Script para poblar la base de datos con datos de ejemplo
"""
import os
import sys

# Agregar el directorio actual al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from run import app, db
from app.models import User, Book, Entity

def seed_database():
    """Poblar la base de datos con datos de ejemplo"""
    
    with app.app_context():
        # Limpiar todo
        User.query.delete()
        Book.query.delete()
        Entity.query.delete()
        db.session.commit()
        
        # ========== CREAR ENTIDADES ==========
        entities_data = [
            {
                'name': 'Centro Escolar La Paz',
                'entity_type': 'Centro Escolar',
                'address': 'Calle Principal 123, Barrio Centro',
                'phone': '555-0101',
                'email': 'contacto@lapazcolegio.edu',
                'contact_person': 'Prof. María González'
            },
            {
                'name': 'Instituto Técnico Superior',
                'entity_type': 'Centro Escolar',
                'address': 'Avenida de la Técnica 456, Zona Industrial',
                'phone': '555-0102',
                'email': 'info@itsuperior.edu',
                'contact_person': 'Ing. Carlos López'
            },
            {
                'name': 'Escuela Primaria Infantil Arcoíris',
                'entity_type': 'Centro Escolar',
                'address': 'Camino del Valle 789, Barrio Sur',
                'phone': '555-0103',
                'email': 'arcoiris@escuelaprimaria.edu',
                'contact_person': 'Lic. Ana Rodríguez'
            },
            {
                'name': 'Colegio Bilingüe Europeo',
                'entity_type': 'Centro Escolar',
                'address': 'Plaza Europa 321, Sector Moderno',
                'phone': '555-0104',
                'email': 'admisiones@colegiobiling.edu',
                'contact_person': 'Dra. Elena Martínez'
            },
            {
                'name': 'Biblioteca Municipal Central',
                'entity_type': 'Biblioteca',
                'address': 'Calle de la Cultura 100, Centro',
                'phone': '555-0201',
                'email': 'biblioteca@municipio.gov',
                'contact_person': 'Lic. Roberto Sánchez'
            },
        ]
        
        entities = []
        for entity_data in entities_data:
            entity = Entity(**entity_data)
            db.session.add(entity)
            entities.append(entity)
        
        db.session.commit()
        print(f"✓ {len(entities)} entidades creadas")
        
        # ========== CREAR USUARIOS ==========
        admin = User(
            username='admin',
            email='admin@biblioteca.com',
            full_name='Administrador',
            is_admin=True,
            phone='555-9999',
            address='Calle Admin 1',
            city='Capital',
            postal_code='00000',
            entity_id=entities[0].id
        )
        admin.set_password('admin123')
        db.session.add(admin)
        
        user = User(
            username='usuario',
            email='usuario@biblioteca.com',
            full_name='Usuario de Prueba',
            phone='555-1234',
            address='Calle Usuario 5',
            city='Provincia',
            postal_code='12345',
            entity_id=entities[1].id
        )
        user.set_password('usuario123')
        db.session.add(user)
        
        db.session.commit()
        print("✓ Usuarios creados (admin: admin/admin123, usuario: usuario/usuario123)")
        
        # ========== CREAR LIBROS ==========
        books_data = [
            {
                'title': 'El Quijote',
                'author': 'Miguel de Cervantes',
                'isbn': '9788491818472',
                'description': 'La novela más famosa de la literatura española.',
                'publication_date': 1605,
                'pages': 1152,
                'copies_total': 5
            },
            {
                'title': '1984',
                'author': 'George Orwell',
                'isbn': '9780451524935',
                'description': 'Una novela distópica sobre un régimen totalitario.',
                'publication_date': 1949,
                'pages': 328,
                'copies_total': 3
            },
            {
                'title': 'Orgullo y Prejuicio',
                'author': 'Jane Austen',
                'isbn': '9780141439518',
                'description': 'Un clásico del romance de la literatura inglesa.',
                'publication_date': 1813,
                'pages': 432,
                'copies_total': 4
            },
            {
                'title': 'El Hobbit',
                'author': 'J.R.R. Tolkien',
                'isbn': '9780547928227',
                'description': 'La aventura de Bilbo Bolsón en la Tierra Media.',
                'publication_date': 1937,
                'pages': 310,
                'copies_total': 6
            },
            {
                'title': 'Harry Potter y la Piedra Filosofal',
                'author': 'J.K. Rowling',
                'isbn': '9780747532699',
                'description': 'El comienzo de la saga de Harry Potter.',
                'publication_date': 1997,
                'pages': 309,
                'copies_total': 8
            },
            {
                'title': 'Cien Años de Soledad',
                'author': 'Gabriel García Márquez',
                'isbn': '9788401405235',
                'description': 'La historia épica de la familia Buendía.',
                'publication_date': 1967,
                'pages': 417,
                'copies_total': 5
            },
            {
                'title': 'El Gran Gatsby',
                'author': 'F. Scott Fitzgerald',
                'isbn': '9780743273565',
                'description': 'Un clásico de la literatura norteamericana del siglo XX.',
                'publication_date': 1925,
                'pages': 180,
                'copies_total': 4
            },
            {
                'title': 'Mujercitas',
                'author': 'Louisa May Alcott',
                'isbn': '9780439023495',
                'description': 'La historia de cuatro hermanas creciendo durante la guerra civil.',
                'publication_date': 1869,
                'pages': 449,
                'copies_total': 3
            },
        ]
        
        for book_data in books_data:
            book = Book(
                title=book_data['title'],
                author=book_data['author'],
                isbn=book_data['isbn'],
                description=book_data['description'],
                publication_date=book_data['publication_date'],
                pages=book_data['pages'],
                copies_total=book_data['copies_total'],
                copies_available=book_data['copies_total']
            )
            db.session.add(book)
        
        db.session.commit()
        print(f"✓ {len(books_data)} libros agregados")
        
        print("\n✓ Base de datos poblada correctamente")

if __name__ == '__main__':
    seed_database()
