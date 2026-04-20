from Customer import Customer
from EventType import EventType
from Product import Product
from Offer import Offer
from OnlineMarketPlace import OnlineMarketPlace
from JobFinder import JobFinder
from ShippingCompany import ShippingCompany

def main():
    marketplace = OnlineMarketPlace()

    # Users
    user1 = Customer("Mahmoud")
    user2 = Customer("Ali")
    user3 = JobFinder("Sara")
    user4 = ShippingCompany("DHL")

    # Subscriptions
    marketplace.subscribe(EventType.NEW_PRODUCT, user1)
    marketplace.subscribe(EventType.NEW_OFFER, user2)
    marketplace.subscribe(EventType.NEW_PRODUCT, user2)
    marketplace.subscribe(EventType.JOB_OPENING, user3)
    marketplace.subscribe(EventType.NEW_PRODUCT, user4)
    marketplace.subscribe(EventType.NEW_OFFER, user4)
    marketplace.subscribe(EventType.JOB_OPENING, user4)


    # أحداث
    marketplace.add_new_product(Product("Laptop", 15000))
    marketplace.add_new_offer(Offer("50% discount"))
    marketplace.add_new_job_opening("Backend Developer")


if __name__ == "__main__":
    main()