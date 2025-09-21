import random
words = ("apple", "tiger", "angel")
# Function to give feedback for each guess
def get_feedback(answer, guess):
    feedback = ""
    for i in range(len(answer)):
        if guess[i] == answer[i]:
            feedback += "🟩"  # correct letter, correct position
        elif guess[i] in answer:
            feedback += "🟨"  # correct letter, wrong position
        else:
            feedback += "⬛"  # letter not in word
    return feedback

def main():
    answer = random.choice(words)  # choose random word
    attempts = 6  
    print("Guess the 5-letter word.")

    for attempt in range(1, attempts + 1):
        guess = input(f"Attempt {attempt}/{attempts}: ").lower()

        if len(guess) != len(answer) or not guess.isalpha():
            print(f"Invalid input! Enter a {len(answer)}-letter word.")
            continue

        feedback = get_feedback(answer, guess)
        print(feedback)

        # check win
        if guess == answer:
            print("YOU WIN! The word was:", answer)
            break
    else:
        # if all attempts used
        print(f"YOU LOSE! The word was: {answer}")

if __name__ == "__main__":
    main()