import pandas as pd
import os

def generate_dummy_dataset():
    data = {
        'title': [
            'President announces new economic policy',
            'Aliens have landed in New York',
            'Scientists discover new species of deep sea fish',
            'Drinking bleach cures all diseases',
            'Tech company releases new smartphone with advanced AI',
            'Earth is actually flat, say anonymous experts',
            'Global warming reaches critical levels according to report',
            'Local man finds dinosaur in his backyard',
            'Stock market hits all-time high',
            'Secret society controls all governments'
        ],
        'text': [
            'The President today announced a comprehensive economic policy aimed at reducing inflation and boosting job growth. The policy includes tax cuts for middle-class families and increased spending on infrastructure.',
            'In a shocking turn of events, extraterrestrial beings have made contact in Times Square. The aliens arrived in a massive saucer and demanded to speak to our leader. Panic has ensued.',
            'Marine biologists have discovered a previously unknown species of fish in the Mariana Trench. The fish, which glows in the dark, has unique adaptations for survival in extreme pressure.',
            'A new internet trend claims that drinking household bleach can cure any illness, from the common cold to serious diseases. Experts are baffled by this dangerous misinformation.',
            'Leading tech giant has unveiled its latest smartphone, featuring an AI assistant capable of writing code and painting masterpieces. The device will be available next month.',
            'A group of internet researchers claims to have definitive proof that the Earth is flat. Their evidence consists of low-resolution videos and misunderstood physics concepts.',
            'A new international climate report warns that global temperatures are rising faster than predicted. Urgent action is needed to prevent catastrophic environmental consequences.',
            'A suburban homeowner claims to have unearthed a live velociraptor while digging a pool. Animal control is currently investigating the bizarre situation.',
            'Wall Street experienced a massive surge today, with major indices hitting record highs. Analysts attribute the rally to strong corporate earnings and positive economic data.',
            'Conspiracy theorists allege that a shadow organization consisting of lizard people is manipulating global events. This theory lacks any credible evidence.'
        ],
        'subject': ['politics', 'News', 'science', 'health', 'technology', 'science', 'environment', 'News', 'business', 'politics'],
        'date': ['2023-10-01', '2023-10-02', '2023-10-03', '2023-10-04', '2023-10-05', '2023-10-06', '2023-10-07', '2023-10-08', '2023-10-09', '2023-10-10'],
        'label': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0] # 1 for True, 0 for Fake
    }
    
    df = pd.DataFrame(data)
    
    # We will simulate the structure of Kaggle dataset which has True.csv and Fake.csv
    df_true = df[df['label'] == 1].drop('label', axis=1)
    df_fake = df[df['label'] == 0].drop('label', axis=1)
    
    # Ensure directory exists
    os.makedirs('dataset', exist_ok=True)
    
    df_true.to_csv('dataset/True.csv', index=False)
    df_fake.to_csv('dataset/Fake.csv', index=False)
    
    print("Dummy dataset created in 'dataset' folder (True.csv, Fake.csv).")

if __name__ == "__main__":
    generate_dummy_dataset()
