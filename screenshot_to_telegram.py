"""
Script to capture screenshot of a specific element from Nifty Indices website
and send it to Telegram using Selenium and Telegram Bot API.
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import requests
from io import BytesIO


class ScreenshotToTelegram:
    def __init__(self, telegram_bot_token, telegram_chat_id):
        """
        Initialize the screenshot capture and Telegram sender.
        
        Args:
            telegram_bot_token: Your Telegram Bot Token (from @BotFather)
            telegram_chat_id: Your Telegram Chat ID (where to send the screenshot)
        """
        self.telegram_bot_token = telegram_bot_token
        self.telegram_chat_id = telegram_chat_id
        self.driver = None
        
    def setup_driver(self, headless=False):
        """Setup Chrome WebDriver with appropriate options."""
        chrome_options = Options()
        if headless:
            chrome_options.add_argument('--headless')
        #chrome_options.add_argument('--no-sandbox')
        #chrome_options.add_argument('--disable-dev-shm-usage')
        #chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('--window-size=1920,1080')
        #chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
        
        #options = webdriver.ChromeOptions()
        CHROME_USER_DATA_PATH = "/home/ubuntu/snap/chromium/common/chromium"
        PROFILE_DIRECTORY = "Profile 1"
        chrome_options.add_argument(f"user-data-dir={CHROME_USER_DATA_PATH}")
        chrome_options.add_argument(f"--profile-directory={PROFILE_DIRECTORY}")
        chrome_options.binary_location = "/usr/bin/chromium-browser"
        service = Service("/usr/bin/chromedriver")
	    #browser = webdriver.Chrome(service=service, options=options)
        
        
        # Initialize the driver
        try:
            self.driver = webdriver.Chrome(service=service,options=chrome_options)
        except Exception as e:
            print(f"Error initializing Chrome driver: {e}")
            print("Make sure ChromeDriver is installed and in your PATH")
            raise
    
    def capture_element_screenshot(self, url, xpath, wait_time=10):
        """
        Capture screenshot of a specific element by XPath.
        
        Args:
            url: Website URL to navigate to
            xpath: XPath of the element to capture
            wait_time: Maximum time to wait for element to appear (seconds)
            
        Returns:
            bytes: Screenshot image as bytes, or None if failed
        """
        try:
            print(f"Navigating to: {url}")
            self.driver.get(url)
            
            # Wait for the page to load
            time.sleep(3)
            
            # Wait for the specific element to be present
            print(f"Waiting for element with XPath: {xpath}")
            element = WebDriverWait(self.driver, wait_time).until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            
            # Scroll element into view
            #self.sdriver.execute_script("arguments[0].scrollIntoView(true);", element)
                   # Ensure the element is fully visible by resizing the window if necessary
            element_height = element.size.get("height", 0)
            current_window = self.driver.get_window_size()
            desired_height = min(max(int(element_height) + 400, current_window["height"]), 9000)
            if desired_height != current_window["height"]:
                self.driver.set_window_size(current_window["width"], desired_height)
                time.sleep(0.5)

            # Scroll the element into view and offset slightly to avoid sticky headers
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'start'});", element)
            self.driver.execute_script("window.scrollBy(0, -20);")
            time.sleep(2)
            
            # Capture screenshot of the element
            print("Capturing screenshot of the element...")
            screenshot_bytes = element.screenshot_as_png
            
            print("Screenshot captured successfully!")
            return screenshot_bytes
            
        except TimeoutException:
            print(f"Timeout: Element with XPath '{xpath}' not found within {wait_time} seconds")
            return None
        except NoSuchElementException:
            print(f"Error: Element with XPath '{xpath}' not found")
            return None
        except Exception as e:
            print(f"Error capturing screenshot: {e}")
            return None
    
    def send_to_telegram(self, image_bytes, caption="Screenshot from Nifty Indices"):
        """
        Send screenshot to Telegram.
        
        Args:
            image_bytes: Image data as bytes
            caption: Caption for the image (optional)
        """
        try:
            url = f"https://api.telegram.org/bot{self.telegram_bot_token}/sendPhoto"
            caption = ""
            
            files = {'photo': ('screenshot.png', BytesIO(image_bytes), 'image/png')}
            data = {'chat_id': self.telegram_chat_id, 'caption': caption}
            
            print("Sending screenshot to Telegram...")
            response = requests.post(url, files=files, data=data)
            
            if response.status_code == 200:
                print("Screenshot sent to Telegram successfully!")
                return True
            else:
                print(f"Error sending to Telegram: {response.status_code}")
                print(f"Response: {response.text}")
                return False
                
        except Exception as e:
            print(f"Error sending to Telegram: {e}")
            return False
    
    def run(self, url, xpath, headless=False, caption="Screenshot from Nifty Indices"):
        """
        Main method to capture screenshot and send to Telegram.
        
        Args:
            url: Website URL
            xpath: XPath of element to capture
            headless: Run browser in headless mode (default: False)
            caption: Caption for Telegram message
        """
        try:
            # Setup driver
            self.setup_driver(headless=headless)
            
            # Capture screenshot
            screenshot_bytes = self.capture_element_screenshot(url, xpath)
            
            if screenshot_bytes:
                # Send to Telegram
                self.send_to_telegram(screenshot_bytes, caption)
            else:
                print("Failed to capture screenshot. Not sending to Telegram.")
                
        except Exception as e:
            print(f"Error in run method: {e}")
        finally:
            # Cleanup
            if self.driver:
                self.driver.quit()
                print("Browser closed.")


def main():
    """Main function to run the script."""
    # Configuration - Set these values
    TELEGRAM_BOT_TOKEN = '8459638682:AAECc4eBvw9V3sNQhmUeDTJaYQ1He9Ms-gw'
    TELEGRAM_CHAT_ID = '582942300'
    
    # Website and element details
    URL = "https://www.niftyindices.com/market-data/index-movers"
    XPATH = '//*[@id="mainInner_C002_Col00"]/div[3]/div/div'
    
    
    # Create instance and run
    screenshot_sender = ScreenshotToTelegram(TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID)
    screenshot_sender.run(
        url=URL,
        xpath=XPATH,
        headless=False,  # Set to True to run without opening browser window
        caption="Nifty Indices - Index Movers Screenshot"
    )


if __name__ == "__main__":
    main()

