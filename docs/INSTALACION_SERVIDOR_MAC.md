# 🚀 GUÍA DE INSTALACIÓN EN SERVIDOR MAC

**Fecha:** 18 de enero de 2026  
**Aplicación:** Sistema de Reserva de Libros (Flask)  
**Entorno:** macOS como servidor en red local o con dominio

---

## 📋 TABLA DE CONTENIDOS

1. [Requisitos Previos](#requisitos-previos)
2. [Preparación de la Aplicación](#preparación-de-la-aplicación)
3. [Instalación de Dependencias del Sistema](#instalación-de-dependencias-del-sistema)
4. [Configuración de Gunicorn](#configuración-de-gunicorn)
5. [Configuración de Nginx](#configuración-de-nginx)
6. [Configuración de Servicio (launchd)](#configuración-de-servicio-launchd)
7. [Certificado SSL/HTTPS](#certificado-sslhttps)
8. [Verificación y Pruebas](#verificación-y-pruebas)
9. [Mantenimiento y Monitoreo](#mantenimiento-y-monitoreo)

---

## 📌 REQUISITOS PREVIOS

```bash
✅ macOS 12 o superior
✅ Python 3.10+ instalado
✅ Homebrew instalado (https://brew.sh)
✅ Virtual environment Python (.venv) activo
✅ Base de datos SQLite poblada (biblioteca.db)
✅ Conocimiento básico de terminal macOS
```

**Verificar Python:**
```bash
python3 --version
```

---

## 🔧 PREPARACIÓN DE LA APLICACIÓN

### 1. Generar SECRET_KEY Segura

```bash
cd /Ruta/a/UD07_Agentes_web_form
source .venv/bin/activate

# Generar clave aleatoria
python3 -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(32))"
```

**Copiar el resultado** (ejemplo: `SECRET_KEY=abc123xyz...`)

### 2. Crear Archivo `.env`

```bash
nano .env
```

Contenido:
```env
FLASK_ENV=production
SECRET_KEY=tu-clave-generada-arriba
FLASK_APP=run.py
```

**Guardar:** Ctrl+O, Enter, Ctrl+X

### 3. Actualizar `config.py`

```bash
nano app/config.py
```

Reemplazar la clase `ProductionConfig` por:

```python
class ProductionConfig(Config):
    """Configuración de producción en Mac"""
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True  # HTTPS obligatorio
    SESSION_COOKIE_HTTPONLY = True
    PREFERRED_URL_SCHEME = 'https'
    
    # Si usas base de datos externa
    # SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
```

### 4. Actualizar `run.py`

Asegúrate que use la configuración de producción:

```bash
nano run.py
```

Verifica que tenga:
```python
import os
from app import create_app

app = create_app(os.getenv('FLASK_ENV', 'production'))

if __name__ == '__main__':
    # En producción, NO ejecutar con app.run()
    # Usar Gunicorn en su lugar
    print("Usa: gunicorn -w 4 -b 127.0.0.1:8000 run:app")
```

### 5. Instalar Gunicorn

```bash
pip install gunicorn
pip freeze > requirements.txt
```

---

## 🍎 INSTALACIÓN DE DEPENDENCIAS DEL SISTEMA

### 1. Instalar Nginx

```bash
brew install nginx
```

Verificar instalación:
```bash
nginx -v
```

### 2. Instalar y Configurar Certbot (para SSL)

```bash
brew install certbot
brew install certbot/certbot/certbot-dns-route53  # Si usas AWS Route53
```

---

## ⚙️ CONFIGURACIÓN DE GUNICORN

### 1. Crear Archivo de Configuración

```bash
nano gunicorn_config.py
```

Contenido:
```python
"""Configuración de Gunicorn para producción"""
import multiprocessing

bind = "127.0.0.1:8000"
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"
timeout = 30
keepalive = 2
max_requests = 1000
max_requests_jitter = 100

# Logging
accesslog = "/var/log/biblioteca_access.log"
errorlog = "/var/log/biblioteca_error.log"
loglevel = "info"

# Procesos
daemon = False
pidfile = "/var/run/gunicorn.pid"
```

### 2. Crear Directorio de Logs

```bash
sudo mkdir -p /var/log
sudo touch /var/log/biblioteca_access.log
sudo touch /var/log/biblioteca_error.log
sudo chown $(whoami) /var/log/biblioteca*.log
```

### 3. Probar Gunicorn Manualmente

```bash
cd /Ruta/a/UD07_Agentes_web_form
source .venv/bin/activate

gunicorn -w 4 -b 127.0.0.1:8000 --config gunicorn_config.py run:app
```

Deberías ver:
```
[2026-01-18 10:00:00 +0000] [12345] [INFO] Listening at: http://127.0.0.1:8000
```

**Ctrl+C para detener**

---

## 🌐 CONFIGURACIÓN DE NGINX

### 1. Crear Archivo de Configuración

```bash
sudo nano /usr/local/etc/nginx/nginx.conf
```

Reemplazar el contenido por:

```nginx
user _www _www;
worker_processes auto;

events {
    worker_connections 1024;
}

http {
    include mime.types;
    default_type application/octet-stream;

    log_format main '$remote_addr - $remote_user [$time_local] "$request" '
                    '$status $body_bytes_sent "$http_referer" '
                    '"$http_user_agent" "$http_x_forwarded_for"';

    access_log /var/log/nginx_access.log main;
    error_log /var/log/nginx_error.log warn;

    sendfile on;
    keepalive_timeout 65;
    gzip on;

    # Upstream Gunicorn
    upstream flask_app {
        server 127.0.0.1:8000 fail_timeout=0;
    }

    # Redirección HTTP a HTTPS
    server {
        listen 80;
        server_name _;  # Cambiar por tu dominio
        
        location / {
            return 301 https://$host$request_uri;
        }
        
        # Permite renovación de certificado Let's Encrypt
        location /.well-known/acme-challenge/ {
            root /var/www/certbot;
        }
    }

    # Servidor HTTPS
    server {
        listen 443 ssl http2;
        server_name tu-dominio.com;  # ⭐ CAMBIAR POR TU DOMINIO

        # Certificados SSL (se generan después)
        ssl_certificate /etc/letsencrypt/live/tu-dominio.com/fullchain.pem;
        ssl_certificate_key /etc/letsencrypt/live/tu-dominio.com/privkey.pem;
        
        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers HIGH:!aNULL:!MD5;
        ssl_prefer_server_ciphers on;
        ssl_session_cache shared:SSL:10m;
        ssl_session_timeout 10m;

        # Headers de seguridad
        add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
        add_header X-Content-Type-Options "nosniff" always;
        add_header X-Frame-Options "SAMEORIGIN" always;
        add_header X-XSS-Protection "1; mode=block" always;

        # Raíz de la aplicación
        root /Ruta/a/UD07_Agentes_web_form;

        # Archivos estáticos
        location /static/ {
            alias /Ruta/a/UD07_Agentes_web_form/app/static/;
            expires 30d;
            add_header Cache-Control "public, immutable";
        }

        # Proxy a Gunicorn
        location / {
            proxy_pass http://flask_app;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_set_header X-Forwarded-Host $host;
            proxy_set_header X-Forwarded-Port $server_port;
            proxy_redirect off;
            proxy_buffering off;
            proxy_request_buffering off;
            client_max_body_size 20M;
        }
    }
}
```

⚠️ **Reemplazar:**
- `tu-dominio.com` por tu dominio real
- `/Ruta/a/UD07_Agentes_web_form` por la ruta completa

### 2. Verificar Configuración

```bash
sudo nginx -t
```

Deberías ver:
```
nginx: the configuration file /usr/local/etc/nginx/nginx.conf syntax is ok
nginx: configuration file /usr/local/etc/nginx/nginx.conf test is successful
```

### 3. Iniciar Nginx

```bash
brew services start nginx
```

Verificar que está corriendo:
```bash
brew services list | grep nginx
```

---

## 🔄 CONFIGURACIÓN DE SERVICIO (launchd)

### 1. Crear Archivo de Configuración

```bash
sudo nano /Library/LaunchDaemons/com.biblioteca.flask.plist
```

Contenido (**reemplazar rutas**):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.biblioteca.flask</string>
    
    <key>ProgramArguments</key>
    <array>
        <string>/Ruta/a/.venv/bin/gunicorn</string>
        <string>-w</string>
        <string>4</string>
        <string>-b</string>
        <string>127.0.0.1:8000</string>
        <string>--config</string>
        <string>gunicorn_config.py</string>
        <string>run:app</string>
    </array>
    
    <key>WorkingDirectory</key>
    <string>/Ruta/a/UD07_Agentes_web_form</string>
    
    <key>StandardOutPath</key>
    <string>/var/log/biblioteca.log</string>
    
    <key>StandardErrorPath</key>
    <string>/var/log/biblioteca_error.log</string>
    
    <key>RunAtLoad</key>
    <true/>
    
    <key>KeepAlive</key>
    <true/>
    
    <key>Restart</key>
    <string>on-failure</string>
    
    <key>RestartDelay</key>
    <integer>10</integer>
    
    <key>EnvironmentVariables</key>
    <dict>
        <key>FLASK_ENV</key>
        <string>production</string>
        <key>PATH</key>
        <string>/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
    </dict>
</dict>
</plist>
```

### 2. Establecer Permisos

```bash
sudo chmod 644 /Library/LaunchDaemons/com.biblioteca.flask.plist
sudo chown root:wheel /Library/LaunchDaemons/com.biblioteca.flask.plist
```

### 3. Cargar el Servicio

```bash
sudo launchctl load /Library/LaunchDaemons/com.biblioteca.flask.plist
```

### 4. Verificar Estado

```bash
sudo launchctl list | grep biblioteca

# Ver logs
tail -f /var/log/biblioteca.log
tail -f /var/log/biblioteca_error.log
```

---

## 🔒 CERTIFICADO SSL/HTTPS

### 1. Obtener Certificado Let's Encrypt

Si tienes dominio registrado:

```bash
sudo certbot certonly --standalone -d tu-dominio.com -d www.tu-dominio.com
```

Si usas IP local (sin dominio):
```bash
# Generar certificado autofirmado
sudo openssl req -x509 -newkey rsa:4096 -nodes -out /etc/letsencrypt/live/localhost/fullchain.pem -keyout /etc/letsencrypt/live/localhost/privkey.pem -days 365

# Crear estructura de directorios
sudo mkdir -p /etc/letsencrypt/live/localhost
```

### 2. Renovación Automática

```bash
sudo launchctl load /Library/LaunchDaemons/com.letsencrypt.renew.plist
```

O crear manualmente:
```bash
sudo nano /Library/LaunchDaemons/com.letsencrypt.renew.plist
```

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.letsencrypt.renew</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/local/bin/certbot</string>
        <string>renew</string>
        <string>--quiet</string>
    </array>
    <key>StartCalendarInterval</key>
    <array>
        <dict>
            <key>Hour</key>
            <integer>3</integer>
            <key>Minute</key>
            <integer>0</integer>
        </dict>
    </array>
</dict>
</plist>
```

---

## ✅ VERIFICACIÓN Y PRUEBAS

### 1. Verificar que todo está corriendo

```bash
# Nginx
brew services list | grep nginx

# Gunicorn
ps aux | grep gunicorn

# Verificar puertos
lsof -i :80
lsof -i :443
lsof -i :8000
```

### 2. Probar la Aplicación

```bash
# Localmente
curl http://127.0.0.1:8000

# A través de Nginx (HTTP a HTTPS)
curl -L http://localhost

# HTTPS (ignorar certificado autofirmado)
curl -k https://localhost
```

### 3. Acceder desde otro equipo

En otra máquina en la red:
```bash
# Obtener IP del Mac
ifconfig | grep "inet " | grep -v 127.0.0.1
```

Luego accede desde navegador:
```
https://192.168.1.xxx
```

---

## 🛠️ MANTENIMIENTO Y MONITOREO

### Comandos Útiles

```bash
# Ver logs en tiempo real
tail -f /var/log/biblioteca_error.log

# Reiniciar Gunicorn
sudo launchctl stop com.biblioteca.flask
sudo launchctl start com.biblioteca.flask

# Reiniciar Nginx
sudo brew services restart nginx

# Ver procesos Python
ps aux | grep -i python

# Verificar uso de recursos
top -p $(pgrep -f gunicorn)

# Detener Gunicorn
sudo launchctl unload /Library/LaunchDaemons/com.biblioteca.flask.plist

# Iniciar nuevamente
sudo launchctl load /Library/LaunchDaemons/com.biblioteca.flask.plist
```

### Monitoreo Continuo

```bash
# Crear script de monitoreo
nano monitor.sh
```

```bash
#!/bin/bash
while true; do
    echo "=== $(date) ==="
    echo "Nginx:"
    brew services list | grep nginx
    echo "Gunicorn:"
    pgrep -f gunicorn > /dev/null && echo "✓ Ejecutándose" || echo "✗ Detenido"
    echo ""
    sleep 60
done
```

```bash
chmod +x monitor.sh
./monitor.sh
```

---

## 📊 CHECKLIST FINAL

- [ ] `SECRET_KEY` generada y en `.env`
- [ ] `config.py` actualizado con `ProductionConfig`
- [ ] Gunicorn instalado y testeado
- [ ] Nginx instalado y configurado
- [ ] Servicio launchd creado y cargado
- [ ] Certificado SSL obtenido
- [ ] Nginx iniciado (`brew services start nginx`)
- [ ] Gunicorn corriendo (`sudo launchctl start com.biblioteca.flask`)
- [ ] Puerto 443 (HTTPS) accesible
- [ ] Base de datos SQLite poblada
- [ ] Archivos estáticos en `/app/static/`
- [ ] Logs monitoreados sin errores

---

## 🚨 TROUBLESHOOTING

**Problema: Puerto 80/443 en uso**
```bash
# Encontrar proceso
sudo lsof -i :80
# Matar proceso
sudo kill -9 <PID>
```

**Problema: Gunicorn no inicia**
```bash
# Ver logs detallados
cat /var/log/biblioteca_error.log

# Probar manualmente
cd /Ruta/a/UD07_Agentes_web_form
source .venv/bin/activate
gunicorn run:app
```

**Problema: Nginx error 502 Bad Gateway**
```bash
# Verificar que Gunicorn está corriendo en 127.0.0.1:8000
curl http://127.0.0.1:8000

# Revisar logs
tail /var/log/nginx_error.log
```

**Problema: Certificado expirado**
```bash
# Renovar manualmente
sudo certbot renew --force-renewal
```

---

## 📞 SOPORTE Y RECURSOS

- [Documentación Nginx](https://nginx.org/en/docs/)
- [Documentación Gunicorn](https://docs.gunicorn.org/)
- [Let's Encrypt](https://letsencrypt.org/)
- [Flask Deployment](https://flask.palletsprojects.com/deployment/)
- [macOS launchd](https://www.manpagez.com/man/5/launchd.plist/)

---

**Versión:** 1.0  
**Última actualización:** 18 de enero de 2026  
**Autor:** Sistema de Automatización
