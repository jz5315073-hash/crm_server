from fastapi import APIRouter
import importlib
import pkgutil

router = APIRouter()

package = "app.api.v1"
package_obj = importlib.import_module(package)

# 遍历 v1 下所有模块，自动把 router include 进来
for _, module_name, _ in pkgutil.iter_modules(package_obj.__path__):
    module = importlib.import_module(f"{package}.{module_name}")
    if hasattr(module, "router"):
        router.include_router(module.router)
