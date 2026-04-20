# 📬 Observer Pattern – Newsletter Notification System

## 🎯 Problem Statement

You are tasked with designing a **newsletter notification system** for an author.

The author publishes content regularly, including:

- 📝 Blog posts  
- 📧 Weekly newsletters  

The system must notify subscribers whenever new content is published.

---

## 👥 Subscriber Requirements

Each subscriber can choose their preferences:

- Receive notifications for **blog posts only**
- Receive notifications for **newsletters only**
- Receive notifications for **both blog posts and newsletters**

Subscribers should also be able to:
- Subscribe to one or more event types
- Unsubscribe at any time
- Stop receiving notifications immediately after unsubscribing

---

## 📌 Event Types

The system supports multiple event types, such as:

- New Blog Post  
- New Newsletter  

---

## 🧠 Expected System Behavior

- When the author publishes a new blog post, only subscribers who opted in for blog updates should be notified.
- When the author publishes a newsletter, only subscribers who opted in for newsletters should be notified.
- Subscribers who unsubscribed must not receive any notifications.

---

# 📐 Observer Design Pattern

## 🔹 Intent

The **Observer Design Pattern** defines a one-to-many dependency between objects so that when one object (the subject) changes state, all its dependents (observers) are automatically notified.

---

## 🔹 Real-World Analogy

Think of YouTube subscriptions:

- A channel (Subject) publishes a video
- All subscribers (Observers) receive notifications automatically
- Subscribers can join or leave at any time

---

## 🔹 Key Participants

### 1. Subject (Publisher)
- Maintains a list of observers
- Provides methods to:
  - Add observers
  - Remove observers
  - Notify observers of changes

---

### 2. Observer (Subscriber)
- Defines an interface for receiving updates
- Gets notified when the subject changes

---

### 3. Concrete Observer
- Implements the observer interface
- Reacts to notifications in a specific way

---

### 4. Concrete Subject
- The actual object that triggers updates (in this case, the Author)
- Sends notifications when new content is published

---

## 🔹 Benefits of Observer Pattern

- 🔄 Loose coupling between publisher and subscribers  
- 📈 Easy to add new subscribers without modifying publisher  
- 🧩 Supports multiple event types  
- ⚡ Real-time notification system design  

---

## 🚀 Goal

Design a system that efficiently handles:

- Subscription management  
- Event-based notifications  
- Dynamic addition/removal of subscribers  

Use appropriate **design patterns** to ensure the system is scalable, maintainable, and loosely coupled.

---
