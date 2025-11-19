import importlib
import pathlib
from fastapi import FastAPI

def load_plugins(app, plugins_path="plugins"):
    plugins_dir = pathlib.Path(plugins_path)
    if not plugins_dir.exists():
        return
    for plugin in plugins_dir.iterdir():
        if plugin.is_dir():
            try:
                module = importlib.import_module(f"{plugins_path}.{plugin.name}")
                if hasattr(module, "router"):
                    app.include_router(module.router)
                    print(f"Plugin loaded: {plugin.name}")
            except Exception as e:
                print(f"Failed to load plugin {plugin.name}: {e}") 
