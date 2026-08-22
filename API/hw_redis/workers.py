import time
import os
from typing import Any

NOTIFICATION_LOG = os.path.join(os.path.dirname(__file__), "notification_log.txt")

def send_notification(article_id: int, article_title: str) -> None:
    time.sleep(2)  
    notification_message = f"Notification sent for Task ID: {article_id}, Title: {article_title}\n"
    with open(NOTIFICATION_LOG, "a") as log_file:
        log_file.write(notification_message)