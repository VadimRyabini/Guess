import random

def guess_number_game():
    print("--- Игра 'Угадай число' ---")
    
    while True: # Главный цикл игры
        # 1. Настройка диапазона
        print("\n--- Настройка игры ---")
        while True:
            try:
                max_val = int(input("Введите максимальное число для загадывания (например, 100 или 1000): "))
                if max_val > 1:
                    break
                print("Ошибка: максимальное число должно быть больше 1!")
            except ValueError:
                print("Ошибка: пожалуйста, введите целое число.")
        
        min_val = 1
        
        # 2. Меню выбора сложности
        print("\nВыберите уровень сложности:")
        print("1 - Легкий (10 попыток)")
        print("2 - Нормальный (7 попыток)")
        print("3 - Сложный (5 попыток)")
        print("4 - Свой вариант (ввести количество вручную)")
        
        choice = input("Ваш выбор (1-4): ").strip()
        
        if choice == '1':
            max_attempts = 10
        elif choice == '2':
            max_attempts = 7
        elif choice == '3':
            max_attempts = 5
        elif choice == '4':
            while True:
                try:
                    user_attempts = int(input("Введите желаемое количество попыток: "))
                    if user_attempts > 0:
                        max_attempts = user_attempts
                        break
                    print("Количество попыток должно быть больше нуля!")
                except ValueError:
                    print("Ошибка: пожалуйста, введите целое число.")
        else:
            print("Некорректный выбор. Установлен Нормальный уровень (7 попыток).")
            max_attempts = 7

        # 3. Основной игровой процесс
        print(f"\nИнструкция: Я загадал число от {min_val} до {max_val}.")
        print(f"У тебя есть {max_attempts} попыток, чтобы его отгадать!\n")
        
        secret_number = random.randint(min_val, max_val)
        attempts_used = 0
        guess = None
        
        while attempts_used < max_attempts:
            user_input = input(f"Попытка {attempts_used + 1} из {max_attempts}. Твой вариант: ")
            
            try:
                guess = int(user_input)
                
                if guess < min_val or guess > max_val:
                    print(f"Внимание: введенное значение должно быть в диапазоне от {min_val} до {max_val}!")
                    continue
                
                attempts_used += 1
                
                if guess == secret_number:
                    print(f"\nПоздравляю, вы угадали! Число {secret_number} найдено за {attempts_used} попыток.")
                    break
                elif guess < secret_number:
                    print("Слишком маленькое. Подсказка: загаданное число БОЛЬШЕ.")
                else:
                    print("Слишком большое. Подсказка: загаданное число МЕНЬШЕ.")
                    
            except ValueError:
                print("Ошибка: случайный неверный ввод. Пожалуйста, введи целое число.")
                
        if attempts_used == max_attempts and guess != secret_number:
            print(f"\nИгра окончена! Достигнуто максимальное число попыток. Я загадывал число {secret_number}.")
            
        # 4. Перезапуск
        replay = input("\nХочешь сыграть еще раз? (введи 'с' для повтора, любой другой символ для выхода): ").lower().strip()
        if replay != 'с':
            print("Спасибо за игру! Завершение программы.")
            break

if __name__ == "__main__":
    guess_number_game()