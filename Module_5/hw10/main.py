import random

MAX_ATTEMPTS = 5


def get_user_int(attempt):
    while True:
        value = input(f"Спроба {attempt}/{MAX_ATTEMPTS}. Введіть число від 1 до 100: ")
        try:
            guess = int(value)
        except ValueError:
            print("Будь ласка, введіть ціле число.")
            continue
        if 1 <= guess <= 100:
            return guess
        print("Число має бути в діапазоні від 1 до 100.")


def guess_the_number():
    secret_number = random.randint(1, 100)

    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = get_user_int(attempt)

        if guess == secret_number:
            print("Вітаємо! Ви вгадали правильне число.")
            return
        elif guess > secret_number:
            print("Занадто високо")
        else:
            print("Занадто низько")

    print(f"Вибачте, у вас закінчилися спроби. Правильний номер був {secret_number}")


if __name__ == "__main__":
    guess_the_number()
