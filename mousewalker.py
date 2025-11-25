import threading
import datetime
import pyautogui # Библиотека для взаимодействия с клавиатурой и мышкой

screensize = pyautogui.size()

def moveMouse(): # Перемещает мышку
    # duration - время, для перемещения мышки в указанную точку
    pyautogui.moveTo(5, screensize[1], duration=1)

def clickMouse(): # Возвращает управление по клику мышки
    pyautogui.click()
    main()

def main():
    hour = datetime.datetime.now().hour
    if hour == 17 or hour == 12:
        print('День закончился. Ты вообще где пропадал?!?!?')
        quit()
    else:
        threading.Timer(5.0, moveMouse).start()
        threading.Timer(10.0, clickMouse).start()

main()