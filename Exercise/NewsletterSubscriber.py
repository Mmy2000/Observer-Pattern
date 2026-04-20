
from Subscriber import Subscriber


class NewsletterSubscriber(Subscriber):
    def __init__(self, name: str):
        self._name = name

    def get_name(self) -> str:
        return self._name
    
    def notify(self, message: str):
        print(f"{self._name} received a new newsletter: {message}")