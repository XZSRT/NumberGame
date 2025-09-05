import random

def generate_secret_number(min_num=1, max_num=100):
    return random.randint(min_num, max_num)

def check_guess(secret, guess):

    if guess < secret:
        return -1
    elif guess > secret:
        return 1
    else:
        return 0

def play_game():
    print("Добро пожаловать в игру 'Угадай число'!")
    print("Я загадал число от 1 до 100. Попробуй угадать!")
    
    secret_number = generate_secret_number()
    attempts = 0
    
    while True:
        try:
            user_guess = int(input("Введите ваше число: "))
            attempts += 1
            
            result = check_guess(secret_number, user_guess)
            
            if result == -1:
                print("Слишком маленькое число! Попробуйте еще раз.")
            elif result == 1:
                print("Слишком большое число! Попробуйте еще раз.")
            else:
                print(f"Поздравляю! Вы угадали число {secret_number} за {attempts} попыток!")
                break
                
        except ValueError:
            print("Пожалуйста, введите целое число!")

if __name__ == "__main__":
    play_game()