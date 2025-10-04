from datetime import datetime, date
import random


def get_current_time():
    return datetime.now().strftime("The current time is %H:%M:%S")


def get_current_date():
    return f"Today's date is {date.today().strftime('%B %d, %Y')}"


def tell_joke():
    jokes = [
        "Why did the computer go to the doctor? Because it had a virus!",
        "Why do Java developers wear glasses? Because they don't C#.",
        "What do you call 8 hobbits? A hobbyte.",
    ]
    return random.choice(jokes)


def give_fact():
    facts = [
        "Octopuses have three hearts.",
        "Honey never spoils.",
        "Bananas are berries, but strawberries are not.",
    ]
    return random.choice(facts)


def flip_coin():
    return f"The coin landed on: {'Heads' if random.choice([True, False]) else 'Tails'}"


def roll_dice():
    return f"You rolled a {random.randint(1, 6)}"


def give_compliment():
    compliments = [
        "You're doing great!",
        "You're a smart cookie!",
        "You light up the room!",
    ]
    return random.choice(compliments)
