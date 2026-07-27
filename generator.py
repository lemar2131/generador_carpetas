import sys
from pathlib import Path

# 1. Tu plano digital de Clean Architecture con comillas y comas
rutas_proyecto = [
    "main.py",
    "requirements.txt",
    ".env",
    "src/__init__.py",
    "src/adapters/__init__.py",
    "src/adapters/ia/__init__.py",
    "src/adapters/ia/ia_controller.py",
    "src/adapters/ia/ia_presenter.py",
    "src/adapters/repositories/__init__.py",
    "src/adapters/repositories/file_product_repository.py",
    "src/adapters/service/__init__.py",
    "src/adapters/service/product_service.py",
    "src/application/__init__.py",
    "src/application/products/__init__.py",
    "src/application/products/repositories/__init__.py",
    "src/application/products/repositories/product_interface.py",
    "src/application/products/use_case/__init__.py",
    "src/application/products/use_case/add.py",
    "src/application/products/use_case/delete.py",
    "src/application/products/use_case/get_all.py",
    "src/application/products/use_case/get_by_id.py",
    "src/application/products/use_case/update.py",
    "src/domain/__init__.py",
    "src/domain/products/__init__.py",
    "src/domain/products/entities.py",
    "src/domain/user/__init__.py",
    "src/domain/user/entities.py",
    "src/infrastructure/__init__.py",
    "src/infrastructure/ai_engine/__init__.py",
    "src/infrastructure/ai_engine/groq_client.py",
    "src/infrastructure/ai_engine/schemas.py",
    "src/infrastructure/storage/__init__.py",
    "src/infrastructure/storage/text_files/__init__.py",
    "test/__init__.py"
]

def main():
    if len(sys.argv) < 2:
        print("Error: Debes indicar la ruta de la carpeta de destino.")
        print("Ejemplo: python3 generador.py /home/tu_usuario/Escritorio/mi_proyecto")
        sys.exit(1)

    carpeta_destino = Path(sys.argv[1]).resolve()

    print(f"Iniciando la creación del proyecto en: {carpeta_destino}\n")

    for ruta_texto in rutas_proyecto:
        ruta_completa = carpeta_destino / ruta_texto
        
        ruta_completa.parent.mkdir(parents=True, exist_ok=True)
        
        ruta_completa.touch()
        
        print(f"  Creado: {ruta_texto}")

    print("\n¡Estructura de Clean Architecture generada con éxito total!")

if __name__ == "__main__":
    main()
