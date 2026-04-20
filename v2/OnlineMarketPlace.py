from typing import Dict, List
from EventType import EventType
from Subscriber import Subscriber
from Product import Product
from Offer import Offer


class OnlineMarketPlace:
    
    def __init__(self):
        self._subscribers: Dict[EventType, List[Subscriber]] = {}
        self._products: List[Product] = []
        self._offers: List[Offer] = []
        self._init_subscriber_events()

    def _init_subscriber_events(self):
        for event in EventType:
            self._subscribers[event] = []
    
    def subscribe(self, event_type: EventType, subscriber: Subscriber):
        self._subscribers[event_type].append(subscriber)

    def unsubscribe(self, event_type: EventType, subscriber: Subscriber):
        self._subscribers[event_type].remove(subscriber)

    def add_new_product(self,product):
        self._products.append(product)
        self.notify_subscribers(EventType.NEW_PRODUCT , f"New product is added: {product.name}")

    def add_new_offer(self,offer):
        self._offers.append(offer)
        self.notify_subscribers(EventType.NEW_OFFER , f"New offer is added: {offer.message}")

    def add_new_job_opening(self, job_title: str):
        self.notify_subscribers(
            EventType.JOB_OPENING,
            f"New opening position is available: {job_title}"
        )

    def notify_subscribers(self,event_type:EventType , message:str):
        for subscriber in self._subscribers[event_type]:
            subscriber.notify(message)