import heapq
from datetime import datetime

# Notification class
class Notification:
    def __init__(self, message, n_type, timestamp):
        self.message = message
        self.n_type = n_type
        self.timestamp = timestamp

# Weight mapping
weights = {
    "placement": 3,
    "result": 2,
    "event": 1
}

# Function to calculate priority
def get_priority(notification):
    return weights[notification.n_type] * 100000 + notification.timestamp

# Function to get top N notifications
def get_top_notifications(notifications, n=10):
    heap = []
    
    for notif in notifications:
        priority = get_priority(notif)
        
        # Min heap (store negative for max behavior)
        heapq.heappush(heap, (-priority, notif))
        
        if len(heap) > n:
            heapq.heappop(heap)

    # Extract sorted result
    result = []
    while heap:
        result.append(heapq.heappop(heap)[1])

    return result[::-1]

# Sample Data
notifications = [
    Notification("Placement Drive", "placement", 1001),
    Notification("Exam Result", "result", 1002),
    Notification("Cultural Fest", "event", 1003),
    Notification("New Placement", "placement", 1004),
    Notification("Workshop", "event", 1005),
]

# Run
top_notifications = get_top_notifications(notifications, 3)

# Output
for n in top_notifications:
    print(n.message, n.n_type, n.timestamp)