#1-import random module
import random

#2- create objects
subjects=[
    # Politics & Leadership
    "Nelson Mandela", "Mahatma Gandhi", "Angela Merkel", "Barack Obama", "Winston Churchill",
    
    # Arts & Literature
    "William Shakespeare", "Leo Tolstoy", "Rabindranath Tagore", "Frida Kahlo", "Pablo Picasso",
    
    # Music
    "Arijit Singh", "Beyoncé", "The Beatles", "Bob Marley", "Lata Mangeshkar",
    
    # Film & Entertainment
    "Charlie Chaplin", "Leonardo DiCaprio", "Amitabh Bachchan", "Meryl Streep", "Jackie Chan",
    
    # Science & Technology
    "Albert Einstein", "Marie Curie", "Stephen Hawking", "Ada Lovelace", "Elon Musk",
    
    # Sports
    "Sachin Tendulkar", "Lionel Messi", "Michael Jordan", "Serena Williams", "Usain Bolt",
    
    # Philosophy & Thought
    "Confucius", "Aristotle", "Karl Marx", "Swami Vivekananda", "Jean-Paul Sartre"
]

actions = [
    "announces", "launches", "cancels", "approves", "rejects",
    "wins", "loses", "signs", "protests", "resigns",
    "joins", "leaves", "supports", "opposes", "criticizes",
    "celebrates", "warns", "demands", "investigates", "arrests",
    "accuses", "admits", "denies", "confirms", "plans",
    "delays", "suspends", "restores", "expands", "reduces",
    "hosts", "visits", "meets", "addresses", "votes",
    "reports", "publishes", "reveals", "predicts", "dances"
]

objects = [
    "broken umbrella",
    "expired coupon",
    "WiFi router",
    "politician's promise",
    "celebrity tweet",
    "school cafeteria food",
    "alarm clock",
    "gym membership card",
    "student loan bill",
    "traffic signal",
    "office printer",
    "diet plan",
    "weather forecast",
    "customer service hotline",
    "new year resolution",
    "coffee machine",
    "parking ticket",
    "group project",
    "airline baggage policy",
    "exam timetable"
]

places = [
    "at Red Fort",
    "in Mumbai local train",
    "on Brooklyn Bridge",
    "at Eiffel Tower",
    "in New York subway",
    "on Oxford Street",
    "at Taj Mahal",
    "in Tokyo metro",
    "on London bus",
    "at Central Park",
    "in Delhi market",
    "on Golden Gate Bridge",
    "at Sydney Opera House",
    "in Paris café",
    "on cricket ground",
    "at railway station",
    "in classroom",
    "on football field",
    "at airport",
    "in hospital ward",
    "LA Parliament"
]

#3- start the headline generation loop
while True:
    subject=random.choice(subjects)
    action=random.choice(actions)
    object=random.choice(objects)
    place=random.choice(places)

    headline =f"BREAKING NEWS: {subject} {action} {object} {place}"
    print("\n"+headline)

    user_input=input("\n Do you want another fake headline? (yes/no)").strip()
    if user_input=="no":
        break

print("\nThanks for using the Fake News Headline Generator. Have a great day")