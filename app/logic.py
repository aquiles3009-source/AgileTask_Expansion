from abc import ABC, abstractmethod


class NotificationService(ABC):
    @abstractmethod
    def send(self, message):
        pass


class ConsoleNotificationService(NotificationService):
    def send(self, message):
        print(f"Notification: {message}")


class Task:
    def _init_(self, title, category="General"):
        self.title = title
        self.category = category
        self.completed = False

    def mark_complete(self, notification_service=None):
        self.completed = True

        if notification_service:
            notification_service.send(f"Task '{self.title}' completed.")

    def _str_(self):
        status = "Done" if self.completed else "Pending"
        return f"{self.title} [{self.category}] - {status}"


if __name__ == "_main_":
    task = Task("Finish AgileTask activity", "University")
    notifier = ConsoleNotificationService()

    print(task)
    task.mark_complete(notifier)
    print(task)