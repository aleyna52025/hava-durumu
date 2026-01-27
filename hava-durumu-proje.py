from tkinter import*
from PIL import ImageTk, Image
import requests

url = 'https://api.openweathermap.org/data/2.5/weather'
api_key = '4d9c29a7202c860fadebeb8b9872df0b'
iconUrl = 'https://openweathermap.org/img/wn/{}@2x.png'

def getWeather(city):
    params = {'q': city, 'appid':api_key, 'lang':'tr'}
    data = requests.get(url,params=params).json()
    if data:
        city = data['name'].capitalize()
        country = data['sys']['country']
        temp = int(data['main']['temp'] - 273.15)
        icon = data['weather'][0]['icon']
        condition = data['weather'][0]['description']
        return(city,country,temp,icon,condition)
    
def main():
    city = cityEntry.get()
    weather = getWeather(city)
    if weather:
        locationLabel['text'] = '{},{}'.format(weather[0],weather[1])
        tempLabel['text'] = '{}°C'.format(weather[2])
        conditionLabel['text'] = weather[4]
        icon = ImageTk.PhotoImage(Image.open(requests.get(iconUrl.format(weather[3]), stream=True).raw))
        iconLabel.configure(image=icon)
        iconLabel.image =icon


app = Tk()
app.geometry('400x550')
app.title("KK Hava Durumu")


cityEntry = Entry(app, justify='center')
cityEntry.pack(fill= BOTH, ipady=10, ipadx=18,pady=5)
cityEntry.focus() # Direkt buraya yazı yazabilmemiz için focus kullanıyoruz

searchButton = Button(app, text='Arama',font=('Arial',15), bg="#4CAF50", fg="white",command=main)
searchButton.pack(fill=BOTH,ipady=10,ipadx=20)

iconLabel = Label(app, bg="#ddeeff")
iconLabel.pack()

locationLabel = Label(app, font=('Arial',40))
locationLabel.pack()

tempLabel = Label(app, font=('Ariel',50,'bold'))
tempLabel.pack()

conditionLabel = Label(app, font=('Ariel',20), bg="#ddeeff")
conditionLabel.pack()

app.mainloop()




