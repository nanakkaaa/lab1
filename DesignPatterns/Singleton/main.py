class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("Створюється нове підключення до БД...")
            cls._instance = super().__new__(cls)
            cls._instance.connected = False
        return cls._instance

    def connect(self):
        if not self.connected:
            print("Підключення до бази даних встановлено")
            self.connected = True
        else:
            print("Вже підключено")

    def disconnect(self):
        if self.connected:
            print("З'єднання закрито")
            self.connected = False

# demo
print("\n=== SINGLETON DEMO ===")
db1 = DatabaseConnection()
db1.connect()

db2 = DatabaseConnection()
db2.connect()

print("Чи один і той самий об'єкт:", db1 is db2)