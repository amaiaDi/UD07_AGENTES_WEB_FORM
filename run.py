"""
Punto de entrada principal de la aplicación Biblioteca Digital
"""
from app import create_app, db
from app.models import User, Book, Rental

app = create_app()

@app.shell_context_processor
def make_shell_context():
    """Contexto de shell para Flask CLI"""
    return {'db': db, 'User': User, 'Book': Book, 'Rental': Rental}

@app.cli.command()
def init_db():
    """Inicializar la base de datos"""
    db.create_all()
    print("Base de datos inicializada correctamente.")

@app.cli.command()
def create_admin():
    """Crear un usuario administrador"""
    import getpass
    
    username = input("Nombre de usuario: ")
    if User.query.filter_by(username=username).first():
        print("El usuario ya existe.")
        return
    
    email = input("Correo electrónico: ")
    if User.query.filter_by(email=email).first():
        print("El correo ya está registrado.")
        return
    
    full_name = input("Nombre completo: ")
    password = getpass.getpass("Contraseña: ")
    confirm_password = getpass.getpass("Confirmar contraseña: ")
    
    if password != confirm_password:
        print("Las contraseñas no coinciden.")
        return
    
    user = User(
        username=username,
        email=email,
        full_name=full_name,
        is_admin=True
    )
    user.set_password(password)
    
    db.session.add(user)
    db.session.commit()
    
    print(f"Usuario administrador '{username}' creado correctamente.")

@app.cli.command()
def seed_db():
    """Llenar la base de datos con datos de ejemplo"""
    # Crear usuario administrador
    if not User.query.filter_by(username='admin').first():
        admin = User(
            username='admin',
            email='admin@biblioteca.com',
            full_name='Administrador',
            is_admin=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        print("✓ Usuario admin creado (usuario: admin, contraseña: admin123)")
    
    # Crear usuario de prueba
    if not User.query.filter_by(username='usuario').first():
        user = User(
            username='usuario',
            email='usuario@biblioteca.com',
            full_name='Usuario de Prueba'
        )
        user.set_password('usuario123')
        db.session.add(user)
        print("✓ Usuario prueba creado (usuario: usuario, contraseña: usuario123)")
    
    # Crear libros de ejemplo
    sample_books = [
        {
            'title': 'El Quijote',
            'author': 'Miguel de Cervantes',
            'isbn': '9788491818472',
            'description': 'La novela más famosa de la literatura española.',
            'copies_total': 5
        },
        {
            'title': '1984',
            'author': 'George Orwell',
            'isbn': '9780451524935',
            'description': 'Una novela distópica sobre un régimen totalitario.',
            'copies_total': 3
        },
        {
            'title': 'Orgullo y Prejuicio',
            'author': 'Jane Austen',
            'isbn': '9780141439518',
            'description': 'Un clásico del romance de la literatura inglesa.',
            'copies_total': 4
        },
        {
            'title': 'El Hobbit',
            'author': 'J.R.R. Tolkien',
            'isbn': '9780547928227',
            'description': 'La aventura de Bilbo Bolsón en la Tierra Media.',
            'copies_total': 6
        },
        {
            'title': 'Harry Potter y la Piedra Filosofal',
            'author': 'J.K. Rowling',
            'isbn': '9780747532699',
            'description': 'El comienzo de la saga de Harry Potter.',
            'copies_total': 8
        },
        {
            'title': 'Cien Años de Soledad',
            'author': 'Gabriel García Márquez',
            'isbn': '9788401405235',
            'description': 'La historia épica de la familia Buendía.',
            'copies_total': 5
        },
        {
            'title': 'El Gran Gatsby',
            'author': 'F. Scott Fitzgerald',
            'isbn': '9780743273565',
            'description': 'Un clásico de la literatura norteamericana del siglo XX.',
            'copies_total': 4
        },
        {
            'title': 'Mujercitas',
            'author': 'Louisa May Alcott',
            'isbn': '9780439023495',
            'description': 'La historia de cuatro hermanas creciendo durante la guerra civil.',
            'copies_total': 3
        },
    ]
    
    added_count = 0
    for book_data in sample_books:
        if not Book.query.filter_by(isbn=book_data['isbn']).first():
            book = Book(
                title=book_data['title'],
                author=book_data['author'],
                isbn=book_data['isbn'],
                description=book_data['description'],
                copies_total=book_data['copies_total'],
                copies_available=book_data['copies_total']
            )
            db.session.add(book)
            added_count += 1
    
    db.session.commit()
    print(f"✓ {added_count} libros agregados a la base de datos")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
