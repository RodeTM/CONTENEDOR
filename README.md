# Sistema de Registro de Puntos de Interés con Base de Datos Geoespacial

## Descripción

Este proyecto consiste en una aplicación web basada en contenedores Docker que permite registrar y consultar puntos de interés geográficos (POI).

El sistema utiliza una base de datos con capacidades geoespaciales, un servidor de aplicaciones y un proxy inverso, todo orquestado mediante Docker Compose.

---

## Arquitectura del Sistema

El sistema está compuesto por los siguientes servicios:

* 🗄️ **Base de datos:** PostgreSQL con extensión PostGIS
* ⚙️ **Backend:** FastAPI (Python)
* 🌐 **Proxy inverso:** Nginx
* 🐳 **Orquestación:** Docker Compose

Todos los servicios se comunican a través de una red interna de Docker.

---

##  Tecnologías utilizadas

* Python 3.11
* FastAPI
* PostgreSQL
* PostGIS
* Nginx
* Docker & Docker Compose

---

##  Estructura del proyecto

```
proyecto-poi/
│
├── backend/
│   ├── main.py
│   ├── Dockerfile
│
├── db/
│   └── seed.sql
│
├── nginx/
│   └── nginx.conf
│
├── docker-compose.yml
└── README.md
```

---

##  Requisitos

* Docker instalado
* Docker Compose instalado
* Sistema operativo Linux / Windows / Mac

---

## 🛠️ Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd proyecto-poi
```

---

### 2. Levantar el sistema

```bash
docker compose up --build
```

---

### 3. Acceder a la aplicación

Abrir en navegador:

```
http://localhost
```

---

## 📡 Endpoints disponibles

### 🔹 Verificación de API

```
GET /
```

---

### 🔹 Listar todos los puntos

```
GET /puntos
```

---

### 🔹 Filtrar por categoría

```
GET /puntos?categoria=cultural
```

---

### 🔹 Búsqueda por proximidad (geoespacial)

```
GET /puntos-cercanos?lat=14.6349&lon=-90.5133&radio=1000
```

---

### 🔹 Documentación automática (Swagger)

```
http://localhost/docs
```

---

##  Funcionalidades principales

* Registro de puntos de interés
* Consulta de todos los puntos
* Filtrado por categoría
* Búsqueda por proximidad geográfica
* Persistencia de datos mediante volúmenes Docker
* Comunicación entre servicios mediante red interna

---

##  Persistencia de datos

Se utiliza un volumen Docker para garantizar que los datos de la base de datos no se pierdan al detener los contenedores.

---

##  Seguridad básica

* Uso de variables de entorno para credenciales
* Red interna de Docker para comunicación entre servicios
* Backend no expuesto directamente (solo a través de Nginx)

---

##  Problemas comunes

###  Error 502 (Bad Gateway)

* Verificar que el backend esté corriendo
* Revisar configuración de Nginx

###  Error psycopg2

* Verificar instalación en Dockerfile
* Reconstruir con:

```bash
docker compose build --no-cache
```

---

##  Autor

Proyecto desarrollado como parte de un curso de sistemas / desarrollo de software.

---

##  Notas

Este proyecto puede ser extendido con:

* Frontend en React o Vue
* Autenticación de usuarios
* Implementación de HTTPS
* Uso de caché con Redis

---
