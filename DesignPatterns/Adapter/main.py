class EuropeanSocket:
    def voltage(self):
        return 220

    def plug_type(self):
        return "EU"

class AmericanDevice:
    def connect(self, voltage, plug_type):
        if voltage == 110 and plug_type == "US":
            return "Пристрій працює"
        else:
            return "Несумісне підключення"

class SocketAdapter:
    def __init__(self, socket):
        self.socket = socket

    def get_compatible_power(self):
        # перетворення параметрів
        return 110, "US"

# demo
print("\n=== ADAPTER DEMO ===")
eu_socket = EuropeanSocket()
device = AmericanDevice()

# без адаптера
result = device.connect(eu_socket.voltage(), eu_socket.plug_type())
print("Без адаптера:", result)

# з адаптером
adapter = SocketAdapter(eu_socket)
voltage, plug = adapter.get_compatible_power()
result = device.connect(voltage, plug)
print("З адаптером:", result)
