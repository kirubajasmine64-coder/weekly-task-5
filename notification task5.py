class Notification:
    def send_message(self):
        print("Sending notification")

class EmailNotification(Notification):
    def send_message(self):
        print("Sending message through Email")


class SMSNotification(Notification):
    def send_message(self):
        print("Sending message through SMS")


class AppNotification(Notification):
    def send_message(self):
        print("Sending message through Mobile App")


n1 = EmailNotification()
n2 = SMSNotification()
n3 = AppNotification()

n1.send_message()
n2.send_message()
n3.send_message()