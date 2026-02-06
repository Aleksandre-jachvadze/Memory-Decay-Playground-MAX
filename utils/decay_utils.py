import random

def apply_decay(memory):
    memory.decay()
    memory.partial_forget()
    if random.random() < 0.1:
        memory.false_revival()
