import datetime
import pyttsx3
import json
import random
import time
import webbrowser
import pyautogui
import requests
import speech_recognition as sr
import wikipedia
from getpass import getpass as gp
import os

TTS_engine = pyttsx3.init("sapi5")
YOUR_NEWS_API_KEY = "your_news_api_key"  # replace with your own key from newsapi.org

def clear():
    os.system('cls')


def userDetails():
    """This function only runs when user has not entered his/her details. It is used to receive details of users and store it in a file for further use."""
    print("WELCOME, I AM GRAVITY. PLEASE FILL THE FOLLOWING DETAILS TO MAKE ME YOUR PERSONAL ASSISTANT.")
    print("FOR RECEIVING CORRECT DETAILS YOU CAN'T GIVE VOICE INPUT\nSORRY FOR THE INCONVENIENCE!!!!!!!")
    speak("WELCOME, I AM GRAVITY , PLEASE FILL THE FOLLOWING DETAILS TO MAKE ME YOUR PERSONAL ASSISTANT, FOR RECEIVING CORRECT DETAILS YOU CAN'T GIVE VOICE INPUT , SORRY FOR THE INCONVENIENCE!!!!!!!")
    while True:
        speak("Enter your name")
        user_name = input("Enter your name : ").capitalize()
        speak("Re-enter your name")
        re_user_name = input("Re-enter your name : ").capitalize()
        if user_name == re_user_name:
            print()
            break
        else:
            speak("Both entries doesn't match, Please re-enter your name..")
            print("Both entries doesn't match. Please re-enter your name..\n")
    while True:
        speak("Enter your gender")
        user_gender = input("Enter your gender (M/F) : ").capitalize()
        if "M" in user_gender or "F" in user_gender:
            break
    while True:
        speak("Enter your Date of birth")
        try:
            user_dob = input("Enter your Date of birth in 'DD MM YYYY' format : ")
            copy_user_dob = user_dob.replace(" ", "")
            int(copy_user_dob)
            speak("Re-enter your Date of birth in the same format")
            re_user_dob = input("Re-enter your Date of birth in the same format : ")
            if user_dob == re_user_dob:
                print()
                break
            else:
                speak("Both entries doesn't match,Please re-enter your date of birth..")
                print("Both entries doesn't match.Please re-enter your DOB..\n")
        except:
            print()
    while True:
        try:
            speak("Enter a 3 digit reset password which you will use to reset me in the future")
            reset_password = int(gp("Enter a 3 digit(no alphabets) reset password which you will use to reset me in the future (You will not see the password, just keep typing.) : "))
            if len(str(reset_password)) == 3:
                speak("Re-enter your reset password ")
                re_reset_password = int(gp("Re-enter your reset password (You will not see the password, just keep typing.) : "))
                if reset_password == re_reset_password:
                    print()
                    break
                else:
                    speak("Both entries doesn't match,Please re-enter reset password..")
                    print("Both entries doesn't match.Please re-enter reset password..\n")
            else:
                speak(f"Reset password was of {len(str(reset_password))} digit(s),Please enter a 3 digit password.")
                print(f"Reset password was of {len(str(reset_password))} digit(s).Please enter a 3 digit password.\n")
        except:
            speak("Please enter a valid password")
            print("Please enter a valid password")
    with open("user_details.txt", "a") as p:
        p.write(f"User Name :{user_name}\nUser Gender :{user_gender}\nUser DOB :{user_dob}\nReset Password :{reset_password}")
    print("I have successfully recorded your details...")
    speak("I have successfully recorded your details...")
    print("Please restart the program. It is important for the details to take effect.\nTHANK YOU")
    speak("Please restart the program , It is important for the details to take effect , THANK YOU")
    quit()


def wish_user():
    """This function runs every time use starts the program. It wishes the user according to time and his/her gender."""
    with open("user_details.txt") as p:
        for line in p:
            if "User Gender" in line:
                break
    user_gender = line.split(":")[1]
    if "F" in user_gender:
        user_gender = "Mam"
    else:
        user_gender = "Sir"
    current_hour = int(datetime.datetime.now().hour)
    if current_hour < 12:
        print(f"Good Morning {user_gender}")
        speak(f"Good Morning {user_gender}")
    elif current_hour >= 12 and current_hour < 16:
        print(f"Good Afternoon {user_gender}")
        speak(f"Good Afternoon {user_gender}")
    else:
        print(f"Good Evening {user_gender}")
        speak(f"Good Evening {user_gender}")


def user_command():
    """This command is used for speech recognition. It takes the voice input from the user and then converts it into the string."""
    global query
    query = ""
    with sr.Microphone() as source:
        try:
            audio = r.listen(source, timeout=5)
            query = r.recognize_google(audio, language="en-in").lower()
        except:
            return "None"
    return query


def speak(text):
    """This is a speak function used to speak anything in computed voice"""
    voices = TTS_engine.getProperty("voices")
    TTS_engine.setProperty("voice", voices[1].id)
    TTS_engine.say(text)
    TTS_engine.runAndWait()


def wish_birthday():
    with open("user_details.txt") as p:
        count = 0
        for dob in p:
            count += 1
            if count == 3:
                break
        dob = dob.replace("User DOB :", "")
        dob = dob.replace("\n", "")
        dob = dob.split(" ")
        b_date = dob[0]
        b_month = dob[1]
        todays_date = str(datetime.date.today())
        todays_date = todays_date.split("-")
        t_date = todays_date[2]
        t_month = todays_date[1]
        if t_date == b_date and t_month == b_month:
            print("Wishing you a very happy birthday.......")
            speak("Wishing you a very happy birthday")


if __name__ == "__main__":
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
    os.chdir(os.path.realpath(__file__).replace(os.path.basename(__file__), ""))
    if "user_details.txt" not in os.listdir(os.path.realpath(__file__).replace(os.path.basename(__file__), "")):
        userDetails()
    wish_user()
    wish_birthday()
    with open("user_details.txt") as p:
        for line in p:
            if "User Gender" in line:
                break
            user_gender = line.split(":")[1]
        if "F" in user_gender:
            user_gender = "Mam"
        else:
            user_gender = "Sir"
    clear()
    print("Listening.....")
    while True:
        query = user_command()

        if "quit" in query or "go to sleep" in query or "have rest now" in query or "see you later" in query or "good night Gravity" in query or "bye bye" in query or "shut up Gravity" in query or "shutup Gravity" in query and "play" not in query and "i quit" not in query:
            print(f"Thanks for giving me rest. See you soon {user_gender}")
            speak(f"Thanks for giving me rest , See you soon {user_gender}")
            clear()
            quit()

        elif "wikipedia" in query and "open wikipedia" not in query:
            query = query.replace("wikipedia", "")
            try:
                result = wikipedia.summary(query, sentences=1).replace(".", " ")
                print("According to Wikipedia...")
                speak("According to Wikipedia")
                print(result)
                speak(result)
            except:
                print("Please make sure that you are connected to the internet.")
                speak("Please make sure that you are connected to the internet")
            print("Listening.....")

        elif "open code" in query or "launch vs code" in query or "open vs" in query:
            code_dir = "C:\\Program Files\\Microsoft VS Code\\Code.exe"
            print("Opening VS Code.")
            speak("Opening vs code")
            os.startfile(code_dir)
            print("Listening.....")

        elif "open whatsapp" in query:
            print("Opening Whatsapp web")
            speak("Opening whatsapp web")
            link = "https://web.whatsapp.com/"
            webbrowser.open(link)
            print("Listening.....")

        elif "gravity" in query and "reset" in query:
            with open("user_details.txt") as p:
                for line in p:
                    if "Reset Password" in line:
                        reset_password = line.split(":")[1].replace("\n", "")
                        break
            print("Enter your 3 digit password to reset me..")
            speak("Enter your 3 digit password to reset me..")
            print("Listening.....")
            query = str(user_command().lower())
            if query == str(reset_password):
                print("Are you sure you want to reset me..")
                speak("Are you sure you want to reset me..")
                print("Listening.....")
                query = user_command().lower()
                if "yes" in query or "sure" in query or "yeah" in query:
                    print("Reseting.......")
                    speak("Reseting")
                    time.sleep(1)
                    os.remove("user_details.txt")
                    print("Reset done successfully....")
                    speak("Reset done successfully")
                    print("Please restart the program.")
                    speak("Please restart the program")
                    quit()
                else:
                    print("Your request was over ridden because of invalid command.")
                    speak("Your request was over ridden because of invalid command")
                    print("Listening.....")
            else:
                print("You have entered wrong password.")
                speak("You have entered wrong password.")
                print("Listening.....")
                query = ""

        elif "open email" in query or "open gmail" in query or "open mail" in query:
            print("Opening G-mail.")
            speak("Opening G-mail.")
            link = "https://mail.google.com/mail/u/0/?tab=rm&ogbl#inbox"
            webbrowser.open(link)
            print("Listening.....")

        elif "open news" in query or "open google news" in query or "open gnews" in query:
            print("Opening Google news.")
            speak("Opening Google news.")
            link = "https://news.google.com/topstories?hl=en-IN&gl=IN&ceid=IN:en"
            webbrowser.open(link)
            print("Listening.....")

        elif "open youtube" in query:
            print("Opening youtube.")
            speak("Opening youtube.")
            link = "https://www.youtube.com/"
            webbrowser.open(link)
            print("Listening.....")

        elif "tell me news" in query or "what's in the news" in query or "whats in the news" in query or "what is in the news" in query or "show me news" in query or "what are the headlines" in query or "todays headline" in query or "today's headline" in query:
            news_number = 1
            Tru = "True"
            news_link = []
            news_list = ["business", "entertainment", "health", "science", "sports", "technology"]
            print("About what you want news sir.")
            speak("About what you want news sir.")
            print("Listening.....")
            while Tru == "True":
                news_category = user_command().lower()
                if ("what you can tell" in news_category or "what do you have" in news_category or "what categories do you have" in news_category):
                    print("Well, I don't have much but I can tell you about.")
                    speak("Well, I don't have much but I can tell you about.")
                    for items in news_list:
                        items = items.capitalize()
                        print(items)
                        speak(items)
                    print("That was all I can give news about.")
                    speak("That was all I can give news about")
                    print("Listening.....")
                elif ("i don't want news" in news_category or "shut up" in news_category or "i dont want news" in news_category or "i dont want any news" in news_category):
                    print("Sorry Sir, I thought you wanted to.")
                    speak("Sorry Sir, I thought you wanted to.")
                    print("Listening.....")
                    break
                elif news_category in news_list:
                    try:
                        url = f"http://newsapi.org/v2/top-headlines?country=in&category={news_category}&apiKey={YOUR_NEWS_API_KEY}"
                        news = requests.get(url).text
                        todays_news = json.loads(news)
                        articles = todays_news["articles"]
                        for article in articles:
                            print()
                            print(f"News {news_number} #")
                            speak(f"News {news_number}")
                            print("TITLE : \n", article["title"].replace("-", "by"))
                            speak(article["title"].replace("-", "by"))
                            time.sleep(1)
                            news_number += 1
                            link_of_news = article["url"]
                            news_link.append(link_of_news)
                            if news_number > 3:
                                print("That was all for today.")
                                speak("That was all for today.")
                                print("Do you want me to open their links ?")
                                speak("Do you want me to open their links")
                                print("Listening.....")
                                link_answer = user_command().lower()
                                if "yes" in link_answer:
                                    print("Opening links of news.")
                                    speak("Opening links of news.")
                                    for item in news_link:
                                        webbrowser.open(item)
                                    news_link.clear()
                                    time.sleep(2)
                                    print("All links opened successfully.")
                                    speak("All links opened successfully.")
                                    Tru = "False"
                                    print("Listening.....")
                                else:
                                    news_link.clear()
                                    print("Links not opened.")
                                    speak("Links not opened.")
                                    Tru = "False"
                                    print("Listening.....")
                                break
                    except:
                        print("It looks like you are not connected to the internet.")
                        speak("It looks like you are not connected to the internet.")
                        print("Listening.....")
                elif news_category not in news_list and news_category != "":
                    print("I don't have news about that. ")
                    speak("I don't have news about that.")
                    print("Listening.....")
                else:
                    news_category = ""

        elif "wish me" in query:
            wish_user()
            print("Listening.....")

        elif "tell me time" in query or "time now" in query or "current time" in query:
            cur_hour = int(datetime.datetime.now().hour)
            cur_minute = int(datetime.datetime.now().minute)
            if cur_hour > 12:
                cur_hour = cur_hour - 12
                am_or_pm = "PM"
            elif cur_hour == 12:
                if cur_minute > 0:
                    am_or_pm = "PM"
                else:
                    am_or_pm = "Noon"
            else:
                am_or_pm = "AM"
            cur_time = f"{cur_hour}:{cur_minute} {am_or_pm}"
            print(f"The time is, {cur_time}")
            speak(f"The time is, {cur_hour} {cur_minute} {am_or_pm}")
            print("Listening.....")

        elif "open google" in query:
            print("Opening Google.com")
            speak("Opening Google.com")
            link = "https://www.google.co.in/"
            webbrowser.open(link)
            print("Listening.....")

        elif "open chrome" in query or "open browser" in query:
            chrome_dir = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            print("Opening Chrome Browser.")
            speak("Opening Chrome Browser.")
            os.startfile(chrome_dir)
            print("Listening.....")

        elif "open calculator" in query:
            calc_dir = "C:\\Windows\\System32\\calc.exe"
            print("Opening Calculator.")
            speak("Opening Calculator.")
            os.startfile(calc_dir)
            print("Listening.....")

        elif "take screenshot" in query or "take screen shot" in query or "take a screenshot" in query:
            image_dir = os.path.expanduser("~\\Pictures\\Screenshots\\Gravity Screenshots")
            print("Taking Screen shot.")
            speak("Taking Screen shot.")
            ss_in_folder = len(os.listdir(image_dir))
            count = ss_in_folder + 1
            ss = pyautogui.screenshot()
            ss.save(f"{image_dir}\\[{count}] GravitySS.png")
            print("Screen shot taken successfully.")
            speak("Screen shot taken successfully.")
            print("Listening.....")

        elif "open screenshots" in query or "open screen shot folder" in query or "open screenshot folder" in query:
            print("Opening Screenshots.")
            speak("Opening Screenshots.")
            screenshot_folder_dir = os.path.expanduser("~\\Pictures\\Screenshots\\Gravity Screenshots")
            os.startfile(screenshot_folder_dir)
            print("Listening.....")

        elif "open wikipedia" in query:
            print("Opening wikipedia.")
            speak("Opening wikipedia.")
            link = "https://www.wikipedia.org/"
            webbrowser.open(link)
            print("Listening......")

        elif "toss a coin" in query or "heads or tails" in query:
            print("Tossing a coin.")
            speak("Tossing a coin.")
            coin = ["Heads", "Tails"]
            coin_side = random.choice(coin)
            print(f"Sir,You got {coin_side}.")
            speak(f"Sir,You got {coin_side}")
            print("Listening.....")

        elif "tell me date" in query or "todays date" in query or "today's date" in query:
            todays_date = str(datetime.date.today())
            date_list = todays_date.split("-")
            month_names = {
                "01": "January",
                "02": "February",
                "03": "March",
                "04": "April",
                "05": "May",
                "06": "June",
                "07": "July",
                "08": "August",
                "09": "September",
                "10": "October",
                "11": "November",
                "12": "December"}
            cur_year = date_list[0]
            cur_month = date_list[1]
            current_month = month_names[cur_month]
            cur_date = date_list[2]
            print(f"Today is : {cur_date}/{current_month}/{cur_year}")
            speak(f"Today is {cur_date} of {current_month} {cur_year}")
            print("Listening.....")

        elif "open stackoverflow" in query or "open stack overflow" in query:
            print("Opening stackoverflow.")
            speak("Opening stackoverflow.")
            link = "https://stackoverflow.com/"
            webbrowser.open(link)
            print("Listening.....")

        elif "open powershell" in query:
            print("Opening Powershell.")
            speak("Opening Powershell Window.")
            powershell_dir = "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe"
            os.startfile(powershell_dir)
            print("Listening")

        elif "who are you" in query:
            print("I am Gravity, your desktop assistant.")
            speak("I am Gravity , your desktop assistant.")
            print("Listening.....")


        elif "open python website" in query:
            print("Opening python's website.")
            speak("Opening python's website.")
            link = "https://www.python.org/"
            webbrowser.open(link)
            print("Listening.....")

        elif "what can you do" in query:
            print("Well, I am a very basic desktop assistant so I can perform basic tasks only.")
            speak("Well, I am a very basic desktop assistant so I can perform basic tasks only.")
            print("Listening.....")

        elif "play music" in query or "play song" in query:
            music_dir = os.path.expanduser("~\\Music")
            music_list = os.listdir(music_dir)
            if "desktop.ini" in music_list:
                music_list.remove("desktop.ini")
            if len(music_list) == 0:
                print("You don't have any songs.")
                speak("You don't have any songs.")
                print("Listening.....")
            else:
                music_chosen = random.choice(music_list)
                os.startfile(os.path.join(music_dir, music_chosen))
                print("Playing Music.....")
                print("Listening.....")

        elif "why is your name gravity" in query:
            print("Because If you fall I will always be there")
            speak("Because If you fall I will always be there.")
            print("Listening.....")

        elif "increase volume" in query:
            for i in range(5):
                pyautogui.press("volumeup")
            speak("This is the audio sample")

        elif "decrease volume" in query:
            for i in range(5):
                pyautogui.press("volumedown")
            speak("This is the audio sample")

        elif "hey gravity" in query or "hay gravity" in query or "are you listening" in query:
            print(f"Yes {user_gender}, tell me what to do.")
            speak(f"Yes {user_gender} ,  tell me what to do.")
            print("Listening.....")

        elif query != "None":
            print(f"User Said : {query.capitalize()}.")
            print("Sorry, I am unable to understand that")
            speak("Sorry, I am unable to understand that")
            print("Listening.....")