from app import db
from datetime import datetime
import random

class Memory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    strength = db.Column(db.Float, default=1.0)
    volatility = db.Column(db.Float, default=0.03)
    importance = db.Column(db.Float, default=1.0)
    entropy = db.Column(db.Float, default=0.0)
    last_accessed = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def decay(self):
        now = datetime.utcnow()
        hours = (now - self.last_accessed).total_seconds() / 3600
        factor = random.uniform(0.8, 1.2)
        self.strength -= hours * self.volatility * factor
        self.strength = max(self.strength, 0)
        self.last_accessed = now

    def partial_forget(self):
        words = self.content.split()
        if len(words) > 2:
            remove_count = max(1, int((1 - self.strength) * len(words)))
            indices = random.sample(range(len(words)), remove_count)
            for i in sorted(indices, reverse=True):
                words.pop(i)
            self.content = " ".join(words)

    def false_revival(self):
        words = self.content.split()
        if len(words) > 2 and random.random() < 0.2:
            random.shuffle(words)
            self.content = " ".join(words)
