# Variables
APP_NAME=fastapi-products
DOCKER_IMAGE=$(APP_NAME):latest

# Crear entorno virtual
venv:
	python -m venv .venv
	.venv/Scripts/activate

# Instalar dependencias
install:
	pip install --upgrade pip
	pip install -r requirements.txt

# Ejecutar la app local
run:
	uvicorn app.main:create_app --factory --reload --port 8000

# Ejecutar tests
test:
	pytest -q --disable-warnings

# Formatear con black
format:
	black app tests

# Construir imagen Docker
docker-build:
	docker build -t $(DOCKER_IMAGE) .

# Correr contenedor
docker-run:
	docker run -p 8000:8000 $(DOCKER_IMAGE)
