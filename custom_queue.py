import random

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        """Add an item to the back of the queue (FIFO order)."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return the front item. Returns None if empty."""
        if self.is_empty():
            return None
        return self.items.pop(0)

    def peek(self):
        """Return the front item without removing it. Returns None if empty."""
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        """Return True if the queue has no items."""
        return len(self.items) == 0

    def select_and_announce_winner(self):
        """
        Randomly selects a winner from the queue, then dequeues all
        customers from the front up to and including the winner.
        This preserves FIFO order — everyone who entered before the
        winner is also removed, simulating a real raffle draw.
        Returns the name of the winning customer.
        """
        if self.is_empty():
            return None

        winner = random.choice(self.items)

        # Dequeue from the front until we remove the winner
        while True:
            customer = self.dequeue()
            if customer == winner:
                break

        return winner
