import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException, TimeoutException

# Load environment variables
load_dotenv()

FB_EMAIL = os.getenv("FB_EMAIL")
FB_PASSWORD = os.getenv("FB_PASSWORD")

class TinderBot:
    def __init__(self):
        if not FB_EMAIL or not FB_PASSWORD:
            raise ValueError("Please set FB_EMAIL and FB_PASSWORD in .env file")
            
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)

    def login(self):
        self.driver.get("http://www.tinder.com")

        # Click Log in
        try:
            login_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[text()="Log in"]')))
            login_button.click()
        except TimeoutException:
            print("Login button not found or not clickable.")
            return

        # Click Login with Facebook
        try:
            time.sleep(2) # Wait for modal to animate
            fb_login = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="modal-manager"]/div/div/div[1]/div/div[3]/span/div[2]/button')))
            fb_login.click()
        except TimeoutException:
            print("Facebook login button not found.")
            return

        # Switch to Facebook login window
        time.sleep(2)
        base_window = self.driver.window_handles[0]
        try:
            fb_login_window = self.driver.window_handles[1]
            self.driver.switch_to.window(fb_login_window)
        except IndexError:
            print("Facebook login window did not open.")
            return

        print(f"Switched to: {self.driver.title}")

        # Enter credentials
        try:
            email = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="email"]')))
            password = self.driver.find_element(By.XPATH, '//*[@id="pass"]')
            
            email.send_keys(FB_EMAIL)
            password.send_keys(FB_PASSWORD)
            password.send_keys(Keys.ENTER)
        except TimeoutException:
            print("Could not find email/password fields.")
            self.driver.switch_to.window(base_window)
            return

        # Switch back to main window
        self.driver.switch_to.window(base_window)
        print(f"Back to: {self.driver.title}")

        # Handle popups
        self.handle_popups()

    def handle_popups(self):
        time.sleep(5) # Wait for page to load after login

        try:
            allow_location_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="modal-manager"]/div/div/div/div/div[3]/button[1]')))
            allow_location_button.click()
            print("Location allowed.")
        except TimeoutException:
            print("Location popup not found.")

        try:
            notifications_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="modal-manager"]/div/div/div/div/div[3]/button[2]')))
            notifications_button.click()
            print("Notifications dismissed.")
        except TimeoutException:
            print("Notifications popup not found.")

        try:
            cookies = self.driver.find_element(By.XPATH, '//*[@id="content"]/div/div[2]/div/div/div[1]/button')
            cookies.click()
            print("Cookies accepted.")
        except NoSuchElementException:
            print("Cookies banner not found.")

    def auto_swipe(self):
        print("Starting auto-swipe...")
        # Tinder free tier only allows 100 "Likes" per day.
        for n in range(100):
            time.sleep(1) # Add a delay between likes to be safe

            try:
                like_button = self.driver.find_element(By.XPATH, '//*[@id="content"]/div/div[1]/div/main/div[1]/div/div/div[1]/div/div[2]/div[4]/button')
                like_button.click()
                print(f"Swiped right! ({n+1})")

            except ElementClickInterceptedException:
                try:
                    match_popup = self.driver.find_element(By.CSS_SELECTOR, ".itsAMatch a")
                    match_popup.click()
                    print("Match popup handled.")
                except NoSuchElementException:
                    time.sleep(2) # Wait and retry
            except NoSuchElementException:
                print("Like button not found, waiting...")
                time.sleep(2)
            except Exception as e:
                print(f"An error occurred: {e}")
                time.sleep(2)

    def close(self):
        self.driver.quit()

if __name__ == "__main__":
    bot = TinderBot()
    try:
        bot.login()
        bot.auto_swipe()
    except Exception as e:
        print(f"Bot crashed: {e}")
    finally:
        bot.close() # Close automatically