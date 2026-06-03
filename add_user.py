#!/usr/bin/env python
"""
Script para agregar usuarios específicos
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from run import app, db
from app.models import User, Entity

with app.app_context():
    # Obtener primera entidad
    entity = Entity.query.first()
    if not entity:
        print("Error: No hay entidades creadas")
        sys.exit(1)
    
    # Crear usuario amaia si no existe
    if not User.query.filter_by(username='amaia').first():
        amaia = User(
            username='amaia',
            email='amaia@biblioteca.com',
            full_name='Amaia García',
            phone='555-1111',
            address='Calle Amaia 10',
            city='Bilbao',
            postal_code='48000',
            entity_id=entity.id
        )
        amaia.set_password('amaia')
        db.session.add(amaia)
        db.session.commit()
        print("✓ Usuario 'amaia/amaia' creado")
    else:
        print("✓ Usuario 'amaia' ya existe")
    
    # Listar todos los usuarios
    users = User.query.all()
    print("\nUsuarios disponibles:")
    for user in users:
        pwd_hint = "admin123" if user.username == "admin" else "usuario123" if user.username == "usuario" else "amaia"
        print(f"  - {user.username} / {pwd_hint}")
