# Crear el entorno virtual de Python
python -m venv venv

# Activar el entorno virtual
.\venv\Scripts\activate

# Actualizar gestor de paquetes pip
.\venv\Scripts\python.exe -m pip install --upgrade pip

# 1. Framework para la API REST
.\venv\Scripts\python.exe -m pip install flask

# 2. Herramienta SAST para análisis de código Python
.\venv\Scripts\python.exe -m pip install bandit

# 3. CLI wrapper para interactuar con LocalStack (AWS CLI local)
.\venv\Scripts\python.exe -m pip install awscli-local

# Trivy (Escaneo de Contenedores): Instálalo mediante WinGet/Chocolatey o ejecuta en la consola:
winget install AquaSecurity.Trivy

# Terraform (Infraestructura como Código): Asegúrate de contar con el binario de Terraform en tu PATH o instálalo vía WinGet:
winget install HashiCorp.Terraform

# Reinicia tus variables locales PATH
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

# Iniciar LocalStack (Emulación de AWS):
docker run -d --name localstack -p 4566:4566 -p 4510-4559:4510-4559 localstack/localstack

# Validar conexión y crear Bucket S3:
.\venv\Scripts\awslocal s3 mb s3://devsecops-bucket

# Ejecutar el Análisis de Código (Bandit):
.\venv\Scripts\bandit -r .

# Construir y Escanear la Imagen Docker (Trivy):
docker build -t devsecops-api .
trivy image devsecops-api


# Inicializar y Auditar Infraestructura (Terraform + tfsec):
terraform init
terraform validate
docker run --rm -v "${PWD}:/src" tfsec/tfsec /src

