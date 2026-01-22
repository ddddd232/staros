class VirtualFS:
    def __init__(self):
        self.fs = {"/": {"home": {}, "etc": {}, "tmp": {}}}

    def list_dir(self, path="/"):
        return list(self.fs.get(path, {}).keys())

    def write_file(self, path, name, content):
        self.fs.setdefault(path, {})[name] = content

    def read_file(self, path, name):
        return self.fs.get(path, {}).get(name)
