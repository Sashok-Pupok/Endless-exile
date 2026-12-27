from code.classes import *

def main():
    # Создаём экземпляр нашего окна
    game = Endless_exile()
    # Вызываем setup() для инициализации игровых объектов
    game.setup()
    # Запускаем игровой цикл! Окно будет работать, пока его не закроют
    arcade.run()

if __name__ == "__main__":
    main()