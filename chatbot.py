from difflib import get_close_matches
from rapidfuzz import process, fuzz
import json
import actions


def get_best_match(user_question: str, questions: dict) -> str | None:
    questions: list[str] = [q for q in questions]
    matches: list = process.extractOne(user_question, questions, scorer=fuzz.ratio)
    # matches: list = get_close_matches(user_question, questions, n=1, cutoff=0.6)
    if matches:
        return matches[0]


def chat_bot(knowledge: dict):
    while True:
        user_input: str = input('You: ')
        best_match: str | None = get_best_match(user_input, knowledge)
        if answer := knowledge.get(best_match):
            if callable(answer):
                print('Bot: ', answer())
            else:
                print('Bot: ', answer)
        else:
            print('Bot: I do not understand...')


if __name__ == '__main__':
    with open('brain.json') as f:
        brain: dict = json.load(f)

    # Map function names to actual functions
    function_map = {
        'get_current_time': actions.get_current_time,
        'get_current_date': actions.get_current_date,
        'tell_joke': actions.tell_joke,
        'give_fact': actions.give_fact,
        'flip_coin': actions.flip_coin,
        'roll_dice': actions.roll_dice,
        'give_compliment': actions.give_compliment
    }

    for key, value in brain.items():
        if value in function_map:
            brain[key] = function_map[value]  # assign function
        else:
            brain[key] = value
    chat_bot(knowledge=brain)
