from EventType import EventType
from Author import Author
from BlogSubscriber import BlogSubscriber
from NewsletterSubscriber import NewsletterSubscriber
from Post import Post
from Newsletter import Newsletter

def main():
    author = Author()

    # Users
    user1 = NewsletterSubscriber("Mahmoud")
    user2 = BlogSubscriber("Ali")


    # Subscriptions
    author.subscribe(EventType.NEWSLETTER, user1)
    author.subscribe(EventType.BLOG_POST, user2)
    author.subscribe(EventType.NEWSLETTER, user2)


    # أحداث
    author.add_blog_post(Post("New Laptop Released", "Check out the latest laptop with amazing features!"))
    author.add_newsletter(Newsletter("Exclusive Offer", "Don't miss our exclusive offer on all products!"))


if __name__ == "__main__":
    main()