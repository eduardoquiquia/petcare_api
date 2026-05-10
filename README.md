# 🐾 PetCare API

API REST desarrollada con **Django** y **Django REST Framework (DRF)** para gestionar mascotas y dueños.

## 👨‍💻 Autor
**Eduardo Quiquia**

---

## 📌 Descripción del Proyecto

PetCare API permite administrar:

- 🐶 **Mascotas**
- 👤 **Dueños**

Cada mascota está asociada a un dueño, lo que permite conocer quién es el responsable de cada mascota.

Toda la gestión se realiza mediante endpoints REST, sin utilizar el panel de administración de Django.

---

## 🛠️ Tecnologías Utilizadas

- Python 3
- Django
- Django REST Framework
- SQLite3

---

## 🚀 Pasos para ejecutar el servidor

```bash
git clone ...
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## 📂 Estructura del Proyecto

```bash
petcare_api/
│── config/
│── pets/
│   │── migrations/
│   │── models.py
│   │── serializers.py
│   │── views.py
│   │── urls.py
│── docs/
│── manage.py
│── requirements.txt
│── README.md
```

---

# 🧪 Evidencias de Funcionamiento

# 🐾 Mascotas

## 📃 GET - Listar Mascotas

GET /api/mascotas/

![GET /api/mascotas/](docs/get_mascotas.png)

---

## ➕ POST - Crear Mascota

POST /api/mascotas/

```json
{
  "nombre": "Firulais",
  "especie": "Perro",
  "edad": 3,
  "dueno": 1
}
```

![POST mascota](docs/post_mascota1.png)

---

## ✏️ PUT - Actualizar Mascota

PUT /api/mascotas/1/

```json
{
  "nombre": "Firulais Actualizado",
  "especie": "Perro",
  "edad": 5,
  "dueno": 1
}
```

![PUT mascota](docs/put_mascota.png)

---

## ❌ DELETE - Eliminar Mascota

DELETE /api/mascotas/1/

![DELETE mascota](docs/delete_mascota.png)

---

# 🔍 Búsqueda de Mascotas

## Buscar por nombre o especie

### 📃 GET - nombre

GET /api/mascotas/?search=Firulais

![Busqueda nombre](docs/get_mascota_nombre.png)

---

### 📃 GET - especie

GET /api/mascotas/?search=Perro

![Busqueda especie](docs/get_mascota_especie.png)

---

# 👤 Dueños

## ➕ POST - Crear Dueño

POST /api/duenos/

```json
{
  "nombre": "Carlos Perez",
  "telefono": "999888777"
}
```

![POST dueño](docs/post_dueno1.png)
![POST dueño](docs/post_dueno2.png)

---

## 📃 GET - Listar Dueños

GET /api/duenos/

![GET dueños](docs/get_duenos.png)

---

## ✏️ PUT - Actualizar Dueño

PUT /api/duenos/1/

```json
{
  "nombre": "Carlos Gomez",
  "telefono": "111222333"
}
```

![PUT dueño](docs/put_dueno1.png)

---

## ❌ DELETE - Eliminar Dueño

DELETE /api/duenos/1/

![DELETE dueño](docs/delete_dueno1.png)

---

# 🔗 Relación entre Mascotas y Dueños

La API muestra información personalizada del dueño dentro de la mascota.

## 📃 GET - Relación Mascota → Dueño

GET /api/mascotas/

![Relacion mascota dueño](docs/duenomascota.png)

---

# ✅ Funcionalidades Implementadas

- CRUD completo de mascotas
- CRUD completo de dueños
- Relación entre mascotas y dueños
- Búsqueda por nombre o especie
- Respuesta personalizada mostrando nombre del dueño
- API REST con Django REST Framework