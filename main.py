#Пятница

from winsound import PlaySound
import config
import GetMicroVoice
import SayText
from fuzzywuzzy import fuzz
import datetime
#from num2t4ru import num2text
from num2words import num2words
import webbrowser
import random
from playsound import playsound
import subprocess
import os
import keyboard
import time
from sound import Sound
import number
import pyautogui


print(f"{config.VA_NAME} (v{config.VA_VER}) начал свою работу ...")
# SayText.va_speak("Добрый день, сэр")

search_value = ''
sound_value = 0


def getSound(voice):
    global sound_value
    voice_list = voice.split

    cmd = filter_cmd(voice)

    for arg in config.VA_CMD_LIST['sound']:
        cmd = cmd.replace(arg, "").strip()

    sound_value = number.word2num(cmd)
        

def va_respond(voice: str):
    #print(voice)
    if voice.startswith(config.VA_ALIAS):
        # обращаются к ассистенту
        #playsound('D:\Python\Friday\sound.wav')
        #SayText.va_speak("Минутку")
        cmd = recognize_cmd(filter_cmd(voice))
        print(cmd['cmd'])
        if cmd['cmd'] == "search":
            SayText.va_speak("Что я должна найти?")
            time.sleep(4)
            GetMicroVoice.va_listen_moment(va_respond_cmd)
        if cmd['cmd'] == 'sound': getSound(voice)
        if cmd['cmd'] not in config.VA_CMD_LIST.keys():
            SayText.va_speak("Что?")
        else:
            execute_cmd(cmd['cmd'])


def va_respond_cmd(voice: str):
    print(voice)
    global search_value
    if voice == "":
        pass
    else:
        s = str(voice).replace('что я должна найти', '')
        s = str(voice).replace('что я должны найти', '')
        search_value = s
    print("yes")
    return


def filter_cmd(raw_voice: str):
    cmd = raw_voice

    for x in config.VA_ALIAS:
        cmd = cmd.replace(x, "").strip()

    for x in config.VA_TBR:
        cmd = cmd.replace(x, "").strip()

    return cmd


def recognize_cmd(cmd: str):
    rc = {'cmd': '', 'percent': 0}
    for c, v in config.VA_CMD_LIST.items():
        for x in v:
            vrt = fuzz.ratio(cmd, x)
            if vrt > rc['percent']:
                rc['cmd'] = c
                rc['percent'] = vrt

    return rc


def execute_cmd(cmd: str):
    if cmd == 'help':
        # help
        text = "Я умею: ..."
        text += "произносить время ..."
        text += "рассказывать анекдоты ..."
        text += "и открывать браузер"
        SayText.va_speak(text)
        pass
    elif cmd == "sleep": # режим сна
        os.system(r'rundll32.exe powrprof.dll,SetSuspendState Standby S0')

    elif cmd == 'ctime':
        # current time
        now = datetime.datetime.now()
        text = "Сейч+ас " + num2words(now.hour, lang='ru') + " часов. " + num2words(now.minute, lang='ru') + ' минут'
        SayText.va_speak(text)
    
    elif cmd == 'shutdown':
        SayText.va_speak("Выключаю")
        os.system('shutdown -s')

    elif cmd == 'sound': #Громкость ////////////////////
        global sound_value
        SayText.va_speak("Минутку")
        current_sound = Sound.current_volume()
        Sound.volume_set(sound_value)
        SayText.va_speak("Установила громкость на "+ str(num2words(sound_value, lang='ru')))

    elif cmd == 'search':
        SayText.va_speak("Сейчас найду")
        global search_value
        for arg in config.VA_CMD_LIST['search']:
            search_value = search_value.replace(arg, "").strip()
        search_value = search_value.replace(' ', '+')
        url = f"https://google.com/search?q={search_value}"
        chrome_path = 'C:/Program Files/Google/Chrome/Application/chrome.exe %s'
        webbrowser.get(chrome_path).open(url)

    elif cmd == 'joke':
        jokes = ['Свекровь говорит невестке: - Живем мы хорошо, не ругаемся, все у нас есть, вот только хата не побелена! - Мама, а краска есть? - Краска есть, да щетки нету! Невестка бежит к свекру, обрезает ему бороду, делает щетку и белит хату. Свекровь: - Вот хата у нас теперь побелена, а окна не покрашены! - Мама, а краска есть? - Да есть, но кисточки нету! Невестка бежит к свекру, обрезает ему усы, делает кисточку и красит окна. Возвращается с работы муж, видит на дереве своего отца и спрашивает: - Папа, что с тобой, почему ты на дереве сидишь? - Сынок, да бабы собрались блины печь, а я не знаю, есть ли у них яйца!',
                 'Попали на необитаемый остров американец, немец и русский. Однажды прибило к острову бутылку, открыли они ее, а оттуда - джинн: - Вы меня освободили, я исполню по два ваших желания! - Мешок денег и домой! - сказал американец и исчез. - Кружку пива и домой! - сказал немец и был таков. - Хорошая была компания, ящик водки и всех обратно! - сказал русский.',
                 '- Блин! - сказал слон, наступив на колобка.']
        SayText.va_speak(random.choice(jokes))

    elif cmd == 'zftsh':
        SayText.va_speak("Открываю")
        chrome_path = 'C:/Program Files/Google/Chrome/Application/chrome.exe %s'
        webbrowser.get(chrome_path).open("https://zftsh.online/course/2869/zadachi-?_listed_mode=0")
        os.startfile(r"C:\Users\alksb\AppData\Local\Programs\Microsoft VS Code\Code.exe")
        os.startfile(r"C:\Users\alksb\Desktop\Яндекс.Музыка.lnk")

    elif cmd == 'music':
        SayText.va_speak("Открываю")
        os.startfile(r"C:\Users\alksb\AppData\Local\Programs\YandexMusic\Яндекс Музыка.exe")
        time.sleep(2)
        keyboard.send('k')

    elif cmd == 'next_track':
        os.startfile(r"C:\Users\alksb\AppData\Local\Programs\YandexMusic\Яндекс Музыка.exe")
        time.sleep(1)
        keyboard.send('n')

    elif cmd == 'previous_track':
        os.startfile(r"C:\Users\alksb\AppData\Local\Programs\YandexMusic\Яндекс Музыка.exe")
        time.sleep(1)
        keyboard.send('p')

    elif cmd == "like":
        os.startfile(r"C:\Users\alksb\AppData\Local\Programs\YandexMusic\Яндекс Музыка.exe")
        time.sleep(1)
        keyboard.send('f')

    elif cmd == 'pause':
        os.startfile(r"C:\Users\alksb\AppData\Local\Programs\YandexMusic\Яндекс Музыка.exe")
        time.sleep(1)
        keyboard.send('k')
        
    elif cmd == 'fort':
        SayText.va_speak("Открываю")
        os.startfile('com.epicgames.launcher://apps/fn%3A4fe75bbc5a674f4f9b356b5c90567da5%3AFortnite?action=launch&silent=true')

    elif cmd == 'open_browser':
        SayText.va_speak("Открываю")
        chrome_path = 'C:/Program Files/Google/Chrome/Application/chrome.exe %s'
        webbrowser.get(chrome_path).open("http://youtube.com")
    
    elif cmd == 'hi':
        SayText.va_speak("У меня всё хорошо, спасибо")

    elif cmd == 'ProjectBabin':
        SayText.va_speak("Опа, какие люди, а не хотите ли вы пойти нахуй?!")
        SayText.va_speak("Прости, тима, у меня юмор такой, ахахаха")

    elif cmd == 'al':
        SayText.va_speak("Здравствуйте, Алексей, я искуственный интеллект, спросите меня, что я умею и я вам отвечу")


# начать прослушивание команд
GetMicroVoice.va_listen(va_respond)