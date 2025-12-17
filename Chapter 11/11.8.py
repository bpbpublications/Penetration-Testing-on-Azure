class MockKeyVault:
    def __init__(self):
        self.store = {}
        self.deleted = {}

    def add_key(self, name, key):
        self.store[name] = key

    def delete_key(self, name):
        if name in self.store:
            self.deleted[name] = self.store.pop(name)

    def recover_key(self, name):
        if name in self.deleted:
            self.store[name] = self.deleted.pop(name)

vault = MockKeyVault()
vault.add_key("user-key", Fernet.generate_key())
vault.delete_key("user-key")
vault.recover_key("user-key")
