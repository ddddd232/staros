import runpy

APP_PERMISSIONS = {
    "terminal": ["fs.read", "fs.write", "net.access"],
    "launcher": [],
}

def check_permission(app, permission):
    return permission in APP_PERMISSIONS.get(app, [])

def run_sandboxed(app_path, state):
    """Run app in isolated namespace"""
    sandbox_globals = {"state": state, "__name__": "__main__"}
    try:
        runpy.run_path(app_path, init_globals=sandbox_globals)
    except Exception as e:
        print(f"[Sandbox] App crashed: {e}")
