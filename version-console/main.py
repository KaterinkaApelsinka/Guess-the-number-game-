from random import randint, choice
import functions
import json

with open("phrases.json", "r", encoding="utf-8") as f:
    phrase = json.load(f)


attempt = 0  # пока используется в самом начале. в будущем будет считать сколько раз было сыграно


def game():
    int_comp = randint(1, 100)
    total = 0
    global attempt
    attempt += 1
    not_int = 0
    print("Я загадала число, а теперь отгадывай!")
    if attempt == 1:
        print(
            "Ах, да, точно, нужно же для такого как ты правила рассказать. Я загадала число от 1 до 100, а теперь давай быстрее пиши свой никчемный ответ."
        )

    game_continues = True
    while game_continues:
        total += 1
        int_gamers, not_int = functions.input_analysis(not_int)

        if int_gamers is None:
            continue

        result = functions.check_int_gamers(int_comp, int_gamers, total)
        text = choice(phrase[result])
        print(text.format(total))
        status = functions.get_game_status(result)
        if status == "winnn":
            game_continues = False


def main():
    print(
        "Привет, человечишка. Я числовая угадайка, которая любит загадывать числа для таких ущербных существ, как ты."
    )
    print(
        "Я не очень рада с тобой видеться, однако кроме тебя никого больше рядом нет.Поэтому ты тоже сойдешь."
    )
    print("Готов к моему замечательному загадыванию числа?")
    m = input()
    print("Ты что-то написал? Я даже не запомнила. Мне и не важно! Все, начали!")
    game_active = True
    while game_active:
        game()

        if not play_again():
            print(
                "Ну и пошел ты на все 4 стороны! Так и думала, что ты тупой, но ты еще и трусом оказался."
            )
            print("Пойду с котом поиграю в игру, он то точно поумнее некоторых будет.")
            game_active = False


def play_again():
    total2 = 0
    while True:
        total2 += 1
        answer = input("Хочешь сыграть ещё? (да/нет): ").lower().strip()
        if answer in ["да", "д", "yes", "y"]:
            return True
        elif answer in ["нет", "н", "no", "n"]:
            return False
        else:
            if total2 == 1:
                print("Не понял. Ответь 'да' или 'нет', тупень ты редкостный!")
            elif total2 == 2:
                print(
                    "Ой, кажется, снова тупость твоя показывается. Ну, подождем, когда снова частичка здравомыслия хоть на миг появится."
                )
            else:
                print(
                    "Ясно. Все таки то, что ты победил было удачей. Ну, удачи. Мне даже немного жаль тебя, Но совсем чуть-чуть.."
                )
                exit()


if __name__ == "__main__":
    main()
