import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton,QLineEdit, QVBoxLayout
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
          def __init__(self):
                  super().__init__()
                  self.city_label = QLabel('Enter city name: ',self)
                  self.city_input = QLineEdit(self)
                  self.weatherButton = QPushButton('Get Weather',self)
                  self.temperatureLabel = QLabel('',self)
                  self.emojiLabel = QLabel('',self)
                  self.descriptionLabel = QLabel('',self)
                  self.initUI()
                  
          def initUI(self):
                    self.setWindowTitle('Weather APP')
                    
                    vbox = QVBoxLayout()
                    vbox.addWidget(self.city_label)
                    vbox.addWidget(self.city_input)
                    vbox.addWidget(self.weatherButton)
                    vbox.addWidget(self.temperatureLabel)
                    vbox.addWidget(self.emojiLabel)
                    vbox.addWidget(self.descriptionLabel)
                    
                    self.setLayout(vbox)  
                    
                    self.city_label.setAlignment(Qt.AlignCenter) 
                    self.city_input.setAlignment(Qt.AlignCenter) 
                    self.temperatureLabel.setAlignment(Qt.AlignCenter) 
                    self.emojiLabel.setAlignment(Qt.AlignCenter) 
                    self.descriptionLabel.setAlignment(Qt.AlignCenter)   

                    self.city_label.setObjectName('cityLabel')
                    self.city_input.setObjectName('cityInput')
                    self.weatherButton.setObjectName('weatherButton')
                    self.temperatureLabel.setObjectName('temperatureLabel')
                    self.emojiLabel.setObjectName('emojiLabel')
                    self.descriptionLabel.setObjectName('descriptionLabel')  
                    
                    self.setStyleSheet("""
                                       QLabel, QPushButton{
                                                 font-fmaily: calibri;
                                       }
                                       QLabel#cityLabel {
                                                 font-size: 40px;
                                                 font-style: italic;
                                       }
                                       QLineEdit#cityInput {
                                                 font-size: 40px;
                                       }
                                       QPushButton#weatherButton {
                                                 font-size: 30px;
                                                 font-weight: bold;
                                       }
                                       QLabel#temperatureLabel {
                                                 font-size: 75px;
                                       }
                                       QLabel#emojiLabel {
                                                 font-size: 100px;
                                       }
                                       QLabel#descriptionLabel {
                                                 font-size: 50px;
                                       }
                                       """) 
                    self.weatherButton.clicked.connect(self.getWeather)
          def getWeather(self):
                    apiKey = 'c833b9d52577be441fc5e77333c84aad'
                    city = self.city_input.text()
                    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={apiKey}'
                    try:
                              response = requests.get(url)
                              response.raise_for_status()
                              data = response.json()
                              if data['cod'] == 200:
                                        self.displayWeather(data)
                    except requests.exceptions.HTTPError as http_error:
                              match response.status_code:
                                        case 400:
                                                  self.displayError('Bad requests:\nPlease check your input')
                                        case 401:
                                                  self.displayError('Unathorized:\nInvalid API key')
                                        case 403:
                                                  self.displayError('Forbidden:\nAccess is denied')
                                        case 404:
                                                  self.displayError('Not found:\nCity not found')
                                        case 500:
                                                  self.displayError('Internal Server Error:\nPlease try again later')
                                        case 502:
                                                  self.displayError('Bad Gateway:\nInvalid response from the server')
                                        case 503:
                                                  self.displayError('Service Unavailable:\nServer is down')
                                        case 504:
                                                  self.displayError('Gatewat Timeout:\nNo response from the server')
                                        case _:
                                                  self.displayError(f'HTTP error occured:\n{http_error}')
                    except requests.exceptions.ConnectionError:
                              print('Connection Error:\nCheck your internet connection')
                    except requests.exceptions.Timeout:
                              print('Timeout Error:\nThe request timed out')
                    except requests.exceptions.TooManyRedirects:
                              print('Too many Redirects:\nCheck the URL')
                    except requests.exceptions.RequestException as req_error:
                              print(f'Request Error:\n{req_error}')
          def displayError(self, message):
                    self.temperatureLabel.setStyleSheet('font-size: 30px;')
                    self.temperatureLabel.setText(message)
                    self.emojiLabel.clear()
                    self.descriptionLabel.clear()
          def displayWeather(self,data):
                    self.temperatureLabel.setStyleSheet('font-size: 75px;')
                    temperature_k = data['main']['temp']
                    temperature_c = temperature_k - 273
                    #temperature_f = (temperature_c * 9/5) + 32
                    weatherID = data['weather'][0]['id']
                    weatherDescription =data['weather'][0]['description']
                    
                    self.temperatureLabel.setText(f'{temperature_c:.0f}*C') 
                    self.emojiLabel.setText(self.weatherEmoji(weatherID))
                    self.descriptionLabel.setText(weatherDescription)  
          @staticmethod
          def weatherEmoji(weatherID):
                    if 200 <= weatherID <= 232:
                              return "⛈"
                    elif 300 <= weatherID <= 321:
                              return "🌦"
                    elif 500 <= weatherID <= 531:
                              return "🌧"
                    elif 600 <= weatherID <= 622:
                              return "❄"
                    elif 701 <= weatherID <= 741:
                              return "🌫"
                    elif  weatherID == 762:
                              return "🌋"
                    elif weatherID == 771:
                              return "🌫☁"
                    elif weatherID == 781:
                              return "🌪"
                    elif weatherID == 800:
                              return "☀"
                    elif 801 <= weatherID <= 804:
                              return "☁"
                    else:
                              return ""
                              
if __name__ == '__main__':
          app = QApplication(sys.argv)
          weather_app = WeatherApp()
          weather_app.show()
          sys.exit(app.exec_())