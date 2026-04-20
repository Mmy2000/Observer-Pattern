from Subscriber import Subscriber

class ShippingCompany(Subscriber):
    def __init__(self, name: str):
        self._name = name

    def get_name(self) -> str:
        return self._name

    def notify(self, message: str):
        print(f"{self._name} is receiving a notification about shipping: {message}")