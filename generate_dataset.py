import pandas as pd
import random

traits = ["Extrovert", "Introvert", "Conscientious", "Agreeable", "Neurotic"]

sentences = {
    "Extrovert": [
        "I love social gatherings and meeting new people.",
        "Being around friends energizes me.",
        "I enjoy going out and talking to strangers.",
        "I am outgoing and enthusiastic.",
        "I love participating in group activities."
    ],
    "Introvert": [
        "I prefer spending time alone or with a close friend.",
        "I enjoy reading books quietly.",
        "I feel drained after social events.",
        "I like to think before I speak.",
        "I prefer deep conversations over small talk."
    ],
    "Conscientious": [
        "I plan everything ahead.",
        "I am organized and detail-oriented.",
        "I complete tasks on time.",
        "I follow rules and schedules.",
        "I am responsible and reliable."
    ],
    "Agreeable": [
        "I care about others' feelings.",
        "I enjoy helping people.",
        "I avoid conflicts whenever possible.",
        "I am empathetic and kind.",
        "I am cooperative in group tasks."
    ],
    "Neurotic": [
        "I get stressed easily.",
        "I worry about small things.",
        "I feel anxious in new situations.",
        "I often feel moody.",
        "I overthink decisions."
    ]
}

data = []
for _ in range(50):  # 50 samples per trait = 250 total
    for trait in traits:
        sentence = random.choice(sentences[trait])
        data.append([sentence, trait])

random.shuffle(data)
df = pd.DataFrame(data, columns=["text", "label"])
df.to_csv("personality_text_dataset.csv", index=False)
print("✔ Dataset created: personality_text_dataset.csv")
print("Total samples:", len(df))
