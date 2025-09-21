import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
print(voices[1].id)
engine.setProperty('voice',voices[1].id)

def speak(audio):
    engine.say(audio)   
    engine.runAndWait()

def wishme():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")

    elif hour>=12 and hour<18:
        speak("Good Afternoon!")

    else:
        speak("Good Evening!")
    speak("I am your Swati, please tell me how may I help you??")


def tekeCommand():
    #it takes microphone input from the user and returns string output

    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold =0.5
        audio=r.listen(source)
    try:
        print("Recognizing....")
        query = r.recognize_google(audio, language='en-in')
        print(f"You said:{query}\n")
    except Exception as e:
        print(e)
        print("say that again please...")
        speak("say that again please")
        return"None"
    return query
if __name__=="__main__":
    wishme()
    while True:

        query = tekeCommand().lower()
        # logic for excuting task based on query

        if 'wikipedia' in query:
            speak('searching wikipedia, please wait....')
            query = query.replace ("wikipedia")
            results = wikipedia.summary (query, sentences=2)
            print(results)
            speak("According to wikipedia")
            speak(results)

        elif 'thank you' in query:
            print("Welcome Sir❤️")
            speak("Welcome sir!")

        elif 'open youtube'in query:
            print("opening youtube...")
            speak("opening youtube")
            webbrowser.open("youtube.com")

        elif 'open facebook'in query:
            print("opening facebook...")
            speak("opening facebook")
            webbrowser.open("facebook.com")

        elif 'open stackoverflow'in query:
            print("opening stackoverflow...")
            speak("opening stackoverflow")
            webbrowser.open("stackoverflow.com")

        elif 'open gmail'in query:
            print("opening your gmail...")
            speak("opening your gmail")
            webbrowser.open("gmail.com")

        elif 'open google'in query:
            print("opening google...")
            speak("opening google")
            webbrowser.open("google.com")

        elif 'play music'in query:
            print("playing music ...")
            speak("playing music")
            music_dir = 'D:\\Koushik\\Music'
            songs = os.listdir(music_dir)
            print(songs)
            os.startfile(os.path.join(music_dir, songs[1]))
            
        elif 'the time'in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"The time is {strTime}")
            speak(f"Sir! The time is {strTime}")
            
        elif 'i love you' in query:
            print("I love you too❤️❤️❤️")
            speak("I love you too")

        elif 'i hate you' in query:
            print("I will kill you🤬🤬")
            speak("I will kill you")
    
        elif "today's weather" in query:
            print("Showing weather details...")
            speak("Showing weather details")
            webbrowser.open("https://www.msn.com/en-in/weather/forecast")
        
        elif 'stupid'in query:
            print("you are also a stupid....")
            speak("you are also a stupid")
            webbrowser.open("google.com")

        elif 'take a photo' in query:
            import cv2
            face_cap = cv2.CascadeClassifier("C:/Users/Koushik/AppData/Local/Programs/Python/Python310/Lib/site-packages/cv2/data/haarcascade_frontalface_default.xml")
            cam = cv2.VideoCapture(0)
            img_counter = 0
            while True:
                ret, video = cam.read()
                col=cv2.cvtColor(video,cv2.COLOR_BGR2GRAY)
                faces=face_cap.detectMultiScale(
                col,
                scaleFactor = 1.1,
                minNeighbors = 5,
                minSize=(30,30),
                flags=cv2.CASCADE_SCALE_IMAGE
                )
                for (x,y,w,h) in faces:
                    cv2.rectangle(video,(x,y),(x+w,y+h),(0,255,0),)
                cv2.imshow("Video Live",video)
                # if cv2.waitKey(10) == ord("a"):
                # break
                k = cv2.waitKey(1)
                if k%256==27:
                    print("Hit to Escape to clossing the wevcame")
                       
                    break
                elif k%256==32:
                    img_name = "opencv_frame_{}.png".format(img_counter)
                    cv2.imwrite(img_name, video)
                    print("{}written!".format(img_name))
                    img_counter+= 1
            cam.release()
            cv2.destroyAllWindows()