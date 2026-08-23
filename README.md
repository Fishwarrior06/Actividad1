# Guia de Creacion de la Actividad 1

**Crear el entorno virtual de Python**

```python -m venv venv```

**Activar el entorno virtual**

```.\venv\Scripts\activate```

**Actualizar gestor de paquetes pip**

```.\venv\Scripts\python.exe -m pip install --upgrade pip```

**1. Framework para la API REST**

```.\venv\Scripts\python.exe -m pip install flask```

**2. Herramienta SAST para análisis de código Python**

```.\venv\Scripts\python.exe -m pip install bandit```

**3. CLI wrapper para interactuar con LocalStack (AWS CLI local)**

```.\venv\Scripts\python.exe -m pip install awscli-local```

**Trivy (Escaneo de Contenedores): Instálalo mediante WinGet/Chocolatey o ejecuta en la consola:**

```winget install AquaSecurity.Trivy```

**Terraform (Infraestructura como Código): Asegúrate de contar con el binario de Terraform en tu PATH o instálalo vía WinGet:**

```winget install HashiCorp.Terraform```

**Reinicia tus variables locales PATH**

```$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")```

**Crea un archivo main.tf**

``` New-Item -ItemType File -Path "main.tf" -Force ```

Mediante un editor de texto haz:

```notepad main.tf```

Dentro de este añade los contenidos de este link a tu [main.tf](https://github.com/Fishwarrior06/Actividad1-DevSecOps/blob/main/main.tf)


# Definir el token en la sesión actual
```$env:LOCALSTACK_AUTH_TOKEN="TU_LOCALSTACK_AUTH_TOKEN_AQUI"```

**Lanzar el contenedor utilizando la variable de entorno**

```docker run -d --name localstack -e LOCALSTACK_AUTH_TOKEN=$env:LOCALSTACK_AUTH_TOKEN -p 4566:4566 -p 4510-4559:4510-4559 localstack/localstack ```

**Instala Ngrok via choco**

```choco install ngrok```

**1. Registrar tu token de autenticación en ngrok**

```ngrok config add-authtoken TU_NGROK_AUTH_TOKEN_AQUI```

**2. Abrir el túnel público hacia el puerto de tu API Flask (puerto 5000)**

```ngrok http 5000```

**Validar conexión y crear Bucket S3:**

```.\venv\Scripts\awslocal s3 mb s3://devsecops-bucket```

```.\venv\Scripts\awslocal s3 ls```

**Ejecutar el Análisis de Código (Bandit):**

```.\venv\Scripts\bandit -r .```

**Construir y Escanear la Imagen Docker (Trivy):**

```docker build -t devsecops-api .```

```trivy image devsecops-api```


**Inicializar y Auditar Infraestructura (Terraform + tfsec):**

```terraform init```

```terraform validate```

```docker run --rm -v "${PWD}:/src" tfsec/tfsec /src```