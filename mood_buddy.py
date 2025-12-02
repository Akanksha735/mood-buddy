import random

jokes = [
    "Why don’t scientists trust atoms? Because they make up everything!",
    "I'm reading a book about anti-gravity. It's impossible to put down!",
    "Why did the scarecrow win an award? Because he was outstanding in his field!"
]

quotes = [
    "You are stronger than you think.",
    "Every day is a fresh start.",
    "Believe you can and you're halfway there."
]

facts = [
    "Honey never spoils.",
    "Octopuses have three hearts.",
    "Bananas are berries, but strawberries are not!"
]

print("🌟 Welcome to MoodBuddy! 🌟")
mood = input("How are you feeling today (happy, sad, normal)? ").lower()

if mood == "happy":
    print("\n😊 Here's a joke for you:")
    print(random.choice(jokes))

elif mood == "sad":
    print("\n💛 Here's a motivational quote to cheer you up:")
    print(random.choice(quotes))

else:
    print("\n🤓 Here's a fun fact:")
    print(random.choice(facts))
