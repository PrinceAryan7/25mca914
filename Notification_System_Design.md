# Stage 1 – Notification System Design

## Approach
We use a priority-based system to display top N unread notifications.

## Priority Calculation
Priority is based on:
1. Notification Type (Placement > Result > Event)
2. Recency (Latest first)

Priority Formula:
priority = weight * constant + timestamp

## Data Structure Used
Min Heap (Priority Queue) of size N (10)

## Why Heap?
- Efficient insertion: O(log n)
- Maintains top N automatically

## Handling New Notifications
- Insert into heap
- If size exceeds 10 → remove lowest priority

## Benefits
- Scalable
- Real-time updates
- Efficient memory usage
