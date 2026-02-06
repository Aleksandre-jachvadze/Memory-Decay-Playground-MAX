import random

def check_collision(memories):
    for i in range(len(memories)):
        for j in range(i+1, len(memories)):
            if random.random() < 0.05:
                # merge two memories partially
                words_i = memories[i].content.split()
                words_j = memories[j].content.split()
                new_content = words_i[:len(words_i)//2] + words_j[len(words_j)//2:]
                memories[i].content = " ".join(new_content)
