"""Modify this module to allow for external library support."""
import importlib.util
import sys
from pathlib import Path

def external_library(file):
  if file[-3:]==".py":
    return load_python(file)
  raise FileNotFoundError(f"{file} doesn't exist, or cannot be processed as a library.")
  # return {},{} # funcs, vars

def load_python(file_path):
  file_path = Path(file_path).resolve()
  if not file_path.exists(): raise FileNotFoundError(f"File not found: {file_path}")
  module_name = f"{file_path.stem}_{hash(str(file_path))}"
  try:
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None: raise ImportError(f"Could not load spec from {file_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return getattr(module, "funcs", {}),getattr(module, "variables", {})
  finally:
    if module_name in sys.modules:
      del sys.modules[module_name]