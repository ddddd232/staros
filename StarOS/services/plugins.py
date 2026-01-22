import os
import importlib.util

PLUGIN_DIR = "plugins"

def load_plugins(state):
    if not os.path.exists(PLUGIN_DIR):
        return
    for file in os.listdir(PLUGIN_DIR):
        if file.endswith(".py"):
            path = f"{PLUGIN_DIR}/{file}"
            name = file[:-3]
            spec = importlib.util.spec_from_file_location(name, path)
            plugin = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(plugin)
            if hasattr(plugin, "init"):
                plugin.init(state)
