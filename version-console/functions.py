from sys import exit


def input_analysis(not_int):  # функция для анализа число или нет
    a = input()
    if not a.isdigit():
        if not_int == 0:
            print(
                "Что за фигню ты написал? Это не числа. Ты дурачок? Повтори-ка набор, я посмотрю, дурачок ты или нет."
            )
            not_int += 1
        elif not_int == 1:
            print("Ну точно дурачок. Ладно, я подожду, пока ты наиграешься.")
            not_int += 1
        elif 10 > not_int > 1:
            print("Да-да. Кааак интересно.")
            not_int += 1
        elif not_int > 10:
            print("Ой, да пошел ты, дебила кусок!")
            exit()
        return None, not_int

    else:
        return int(a), 0

        # функция, говорящая нам холодно, горячо или победа


def check_int_gamers(int_comp, int_gamers, total):
    if 0 < int_gamers <= 100:
        if int_comp == int_gamers:
            if total > 10:
                return "victory11"
            elif total > 5:
                return "victory5"
            elif total > 3:
                return "victory3"
            else:
                return "victory1"

        if (
            int_comp + 5 >= int_gamers > int_comp
            or int_comp - 5 <= int_gamers < int_comp
        ):
            return "hot"
        elif (
            int_comp + 10 >= int_gamers > int_comp
            or int_comp - 10 <= int_gamers < int_comp
        ):
            return "warm"
        elif (
            int_comp + 30 >= int_gamers > int_comp
            or int_comp - 30 <= int_gamers < int_comp
        ):
            return "cold"
        elif int_gamers < int_comp - 30 or int_gamers > int_comp + 30:
            return "cold_cold"

    else:
        return "n > 100"


def get_game_status(result):
    if result in ["victory11", "victory5", "victory3", "victory1"]:
        if result == "victory1":
            exit()
        else:
            return "winnn"
    else:
        return "continue"
