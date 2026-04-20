
from typing import Dict, List
from EventType import EventType
from Subscriber import Subscriber
from Post import Post
from Newsletter import Newsletter

class Author:
    def __init__(self):
        self._subscribers: Dict[EventType, List[Subscriber]] = {}
        self._init_subscriber_events()
        self._blog_posts: List[Post] = []
        self._newsletters: List[Newsletter] = []
    
    def _init_subscriber_events(self):
        for event in EventType:
            self._subscribers[event] = []

    def subscribe(self, event_type: EventType, subscriber: Subscriber):
        self._subscribers[event_type].append(subscriber)

    def unsubscribe(self, event_type: EventType, subscriber: Subscriber):
        self._subscribers[event_type].remove(subscriber)
    
    def add_blog_post(self, post: Post):
        self._blog_posts.append(post)
        self._notify_subscribers(EventType.BLOG_POST , f"New blog post is added: {post.get_title()}")
    
    def add_newsletter(self, newsletter: Newsletter):
        self._newsletters.append(newsletter)
        self._notify_subscribers(EventType.NEWSLETTER , f"New newsletter is added: {newsletter.get_title()}")

    def _notify_subscribers(self,event_type:EventType , message:str):
        for subscriber in self._subscribers[event_type]:
            subscriber.notify(message)