from selenium import webdriver
from userinfo import username,password
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service#Yani Service, “tarayıcıyı çalıştırmak için gereken aracı yönet” demek.
from webdriver_manager.chrome import ChromeDriverManager #Bilgisayarda Chrome sürümünü kontrol eder,
                                                         #Uyumlu ChromeDriver’ı indirir,
                                                         #Dosya yolunu döndürür.
from selenium.webdriver.common.by import By
import time
class Instagram:
    def __init__(self,username,password):
        self.username=username
        self.password=password
        self.browser=webdriver.Chrome(service=Service(ChromeDriverManager().install()))
       
    def sigIn(self):
       self.browser.get('https://www.instagram.com/?flo=true')
       time.sleep(5)
       name=self.browser.find_element(By.NAME,'username')
       password=self.browser.find_element(By.NAME,'password')
       time.sleep(6)
       name.send_keys(self.username)
       password.send_keys(self.password)
       password.send_keys(Keys.ENTER)


    def getFollowers(self):
        pass

    def Followers(self,username):
        pass


    def unFollowers(self,username):
        pass

    def closeBrowser(self):
        self.browser.quit()



app=Instagram(username,password)
app.sigIn()

while True:
    time.sleep(1)
# app.getFollowers()
# app.Followers()
# app.unFollowers()


# app.getFollowers()
# app.Followers()
# app.unFollowers()
# İş bitince
# app.closeBrowser()
