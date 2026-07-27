import sys
from pathlib import Path

# 1. Tu plano digital de Clean Architecture con comillas y comas
rutas_myauthuser = [

    # Archivos raíz
    "pyproject.toml",
    "README.md",
    "LICENSE",

    # Paquete principal
    "src/myauthuser/__init__.py",

    # Services
    "src/myauthuser/services/__init__.py",
    "src/myauthuser/services/password_service.py",
    "src/myauthuser/services/jwt_service.py",

    # Use Cases
    "src/myauthuser/usecases/__init__.py",
    "src/myauthuser/usecases/login.py",
    "src/myauthuser/usecases/register.py",

    # Repositories
    "src/myauthuser/repositories/__init__.py",
    "src/myauthuser/repositories/user_repository.py",

    # Models
    "src/myauthuser/models/__init__.py",
    "src/myauthuser/models/user.py",

    # Schemas
    "src/myauthuser/schemas/__init__.py",
    "src/myauthuser/schemas/auth_schema.py",

    # Exceptions
    "src/myauthuser/exceptions/__init__.py",
    "src/myauthuser/exceptions/auth_exceptions.py",

    # Dependencies
    "src/myauthuser/dependencies.py",

    # Tests
    "tests/__init__.py",
    "tests/test_password_service.py",
    "tests/test_jwt_service.py",
]
def main():
    if len(sys.argv) < 2:
        print("Error: Debes indicar la ruta de la carpeta de destino.")
        print("Ejemplo: python3 generador.py /home/tu_usuario/Escritorio/mi_proyecto")
        sys.exit(1)

    carpeta_destino = Path(sys.argv[1]).resolve()

    print(f"Iniciando la creación del proyecto en: {carpeta_destino}\n")

    for ruta_texto in rutas_myauthuser:
        ruta_completa = carpeta_destino / ruta_texto
        
        ruta_completa.parent.mkdir(parents=True, exist_ok=True)
        
        ruta_completa.touch()
        
        print(f"  Creado: {ruta_texto}")

    print("\n¡Estructura de Clean Architecture generada con éxito total!")

if __name__ == "__main__":
    main()
