import time
from Selenium_Utils import SeleniumUtils
import sys
import os
from selenium.webdriver.common.keys import Keys


class MarketPlaceLogin:
    def __init__(self, google_email="", google_password="", phantom_wallet_pin="", phantom_wallet_password="", solana_token_address="", image_directory="", title_text="", pitch_text="", pay_full_name="", pay_email="", pay_country="", pay_address="", pay_post_zip_code="", pay_street_name="", pay_street_number=""):
        # Settings come from environment variables so no credentials are stored in the code.
        self.google_email = google_email or os.getenv("GOOGLE_EMAIL", "")
        self.google_password = google_password or os.getenv("GOOGLE_PASSWORD", "")
        self.phantom_wallet_pin = phantom_wallet_pin or os.getenv("PHANTOM_WALLET_PIN", "")
        self.phantom_wallet_password = phantom_wallet_password or os.getenv("PHANTOM_WALLET_PASSWORD", "")
        self.solana_token_address = solana_token_address or os.getenv("SOLANA_TOKEN_ADDRESS", "")
        self.image_directory = image_directory or os.getenv("IMAGE_DIRECTORY", "")
        self.title_text = title_text or os.getenv("TITLE_TEXT", "")
        self.pitch_text = pitch_text or os.getenv("PITCH_TEXT", "")
        self.pay_full_name = pay_full_name or os.getenv("PAY_FULL_NAME", "")
        self.pay_email = pay_email or os.getenv("PAY_EMAIL", "")
        self.pay_country = pay_country or os.getenv("PAY_COUNTRY", "")
        self.pay_address = pay_address or os.getenv("PAY_ADDRESS", "")
        self.pay_street_name = pay_street_name or os.getenv("PAY_STREET_NAME", "")
        self.pay_street_number = pay_street_number or os.getenv("PAY_STREET_NUMBER", "")
        self.pay_post_zip_code = pay_post_zip_code or os.getenv("PAY_POST_ZIP_CODE", "")
        self._selenium = SeleniumUtils()
        self.execute_process()
        self._selenium.close_session()

    def execute_process(self):
        # self.phantom_wallet_login()
        self.navigate_marketplace()
        self.token_advertising_order()
        self.token_advertising_pay()

    def phantom_wallet_login(self):
        print("phantom_wallet_login")
        try:
            # self.wait_for_screen_switch(2, page_title="Phantom Wallet")
            self.switch_screen("phantom wallet")
            phantom_wallet_page = "//main"
            already_wallet_button = "//div/button[.='I already have a wallet']"
            add_seedless_wallet = "//div[.='Add Seedless Wallet']"
            continue_with_email = "//button[.='Continue with Email']"
            google_email = "//div[text()='Google']"
            enter_pin = '//div[.="Enter your PIN"]'
            enter_pin_input = '//input[@type="password"]'
            continue_button = "//button[.='Continue']"
            loading_wallet = "//div[.='Loading wallet']"
            password_input ='//input[@type="password" and @name="password"]'
            confirm_password_input ='//input[@type="password" and @name="confirmPassword"]'
            agree_checkbox = '//input[@type="checkbox"]'
            continue_button_loading = continue_button + "/div"
            get_started_button = "//button[.='Get Started']"
            self._selenium.driver.refresh()
            self._selenium.wait_for_element_presence(phantom_wallet_page)
            self._selenium.wait_for_element_intractable(already_wallet_button)
            self._selenium.click_element(already_wallet_button)
            self._selenium.wait_for_element_intractable(add_seedless_wallet, 5)
            self._selenium.click_element(add_seedless_wallet)
            self._selenium.wait_for_element_intractable(continue_with_email)
            self._selenium.click_element(continue_with_email)
            self._selenium.wait_for_element_intractable(google_email, wait_secs=5)

            self._selenium.click_element(google_email)
            time.sleep(5)
            # self.wait_for_screen_switch(3, page_title="Phantom Wallet Google Auth")
            self.switch_screen("google auth")
            self.google_login()
            self.switch_screen("phantom wallet")
            #self.switch_screen("marketplace")
            self._selenium.wait_for_element_presence(enter_pin)
            self._selenium.fill_keys_value(enter_pin_input, self.phantom_wallet_pin)
            self._selenium.click_element(continue_button)
            self._selenium.wait_for_loading_to_finish(loading_wallet)
            self._selenium.wait_for_element_intractable(password_input)
            self._selenium.fill_keys_value(password_input, self.phantom_wallet_password)
            self._selenium.fill_keys_value(confirm_password_input, self.phantom_wallet_password)
            self._selenium.click_element(agree_checkbox)
            self._selenium.click_element(continue_button)
            self._selenium.wait_for_loading_to_finish(continue_button_loading)
            self._selenium.wait_for_element_intractable(get_started_button)
            self._selenium.driver.close()

        except Exception as error:
            print(f"phantom_wallet_login() error: {error}")

    def navigate_marketplace(self):
        print("navigate_marketplace")
        self.wait_for_screen_switch(2, page_title="Phantom Wallet")
        self.switch_screen("marketplace")
        sign_in_button = "//a[.='Sign In']"
        marketplace_heading = "//section[@class='flex-grow']//h1"
        sign_in_button_auth = "//div[contains(@class, 'full rounded')]"
        sign_out_button = "//button[.='Sign Out']"

        try:
            self._selenium.go_to_url("https://marketplace.dexscreener.com/")
            self._selenium.wait_for_element_presence(marketplace_heading)
            self._selenium.wait_for_element_intractable(sign_in_button)
            self._selenium.click_element(sign_in_button)
            self._selenium.wait_for_element_intractable(sign_in_button_auth)
            self._selenium.click_element(sign_in_button_auth)
            time.sleep(10)
            # self._selenium.wait_for_element_intractable(sign_out_button)
            self.switch_screen("google auth")
            self.google_login()
            self.switch_screen("marketplace")
            self.close_shadow_popup()
            self.switch_screen("marketplace")
        except Exception as error:
            print(f"navigate_marketplace() error: {error}")

    def  token_advertising_order(self):
        print("token_advertising_order")
        order_url = "https://marketplace.dexscreener.com/product/ad/order"
        advertising_heading = "//h1[.='Token Advertising']"
        chain_dropdown = "//button[@type='button' and @role='combobox']"
        chain_dropdown_search = "//input[@role='combobox' and @type='text']"
        chain_dropdown_search_result = "//button[@type='button']//span"
        token_address_input = "//input[@name='tokenIdentity.tokenAddress']"
        token_address_loading = "//span[contains(., 'Verifying token')]"
        token_address_successful = "//span[contains(., 'Ads can be purchased')]"
        unsuccessful_message = "(//p[contains(@class, 'text-destructive')])[1]"
        ad_package_1 = "(//div[@role='radiogroup']/div/button[@type='button']//following-sibling::label)[1]"
        title_input = "//label[.='Title']//parent::div//input"
        pitch_input = "//label[.='Pitch']//parent::div//input"
        image_input = "//label[.='Upload image']//parent::div//input"
        # image_input_click = "//label[.='Upload image']"
        uploading_image_loading = "//span[.='Uploading']"
        uploading_image_successful_message = "//div/img/parent::div//button"
        check_box_1 = "(//button[@role='checkbox' and @type='button'])[1]"
        check_box_2 = "(//button[@role='checkbox' and @type='button'])[2]"
        order_now = "//button[.='Order Now']"
        order_now_saving_loading = "//span[.= 'Saving']"
        order_now_redirecting_loading = "//span[.= 'Redirecting']"
        order_now_error_message = order_now + "/following-sibling::p[contains(@class, 'text-destructive')]"
        thank_you_message = "//h1[.='Thank you!']"
        thank_you_message_order_no = f"({thank_you_message}/parent::div//p)[1]"
        sign_in_button = "//a[.='Sign In']"
        sign_in_button_auth = "//div[contains(@class, 'full rounded')]"
        sign_out_button = "//button[.='Sign Out']"

        try:
            self._selenium.go_to_url(order_url)
            self._selenium.wait_for_element_presence(advertising_heading)
            if self._selenium.isElementPresent("//h1[.='Account required!']"):
                print("Account required!")
                self._selenium.click_element(sign_in_button)
                self._selenium.wait_for_element_intractable(sign_in_button_auth)
                self._selenium.click_element(sign_in_button_auth)
                time.sleep(10)
                if not self._selenium.isElementPresent(sign_out_button):
                    self.switch_screen("google auth")
                    self.google_login()
                    self.switch_screen("marketplace")
                self._selenium.go_to_url(order_url)
                self._selenium.wait_for_element_presence(advertising_heading)
            self._selenium.wait_for_element_intractable(chain_dropdown)
            self._selenium.click_element(chain_dropdown)
            self._selenium.fill_keys_value(chain_dropdown_search, "Solana")
            self._selenium.wait_for_element_intractable(chain_dropdown_search_result, wait_secs=10)
            self._selenium.click_element(chain_dropdown_search_result)
            self._selenium.fill_keys_value(token_address_input, self.solana_token_address)
            self._selenium.wait_for_loading_to_finish(token_address_loading)
            if self._selenium.isElementPresent(token_address_successful):
                token_address_successful_text = self._selenium.get_element_text(token_address_successful)
                print(token_address_successful_text)
            else:
                if self._selenium.isElementPresent(unsuccessful_message):
                    token_address_unsuccessful_text = self._selenium.get_element_text(unsuccessful_message)
                    print(token_address_unsuccessful_text)
                    # return False
            self._selenium.click_element(ad_package_1)
            self._selenium.fill_keys_value(title_input, self.title_text)
            self._selenium.fill_keys_value(pitch_input, self.pitch_text)
            self._selenium.fill_keys_value(image_input, self.image_directory)

            self._selenium.wait_for_loading_to_finish(uploading_image_loading)
            if self._selenium.isElementPresent(uploading_image_successful_message):
                uploading_image_successful_text = self._selenium.get_element_text(uploading_image_successful_message)
                print(uploading_image_successful_text)
            else:
                if self._selenium.isElementPresent(unsuccessful_message):
                    uploading_image_unsuccessful_text = self._selenium.get_element_text(unsuccessful_message)
                    print(uploading_image_unsuccessful_text)
            self._selenium.click_element(check_box_1)
            self._selenium.click_element(check_box_2)
            self._selenium.click_element(order_now)
            self._selenium.wait_for_loading_to_finish(order_now_saving_loading)
            self._selenium.wait_for_loading_to_finish(order_now_redirecting_loading)
            if self._selenium.isElementPresent(order_now_error_message):
                order_now_error_message_text = self._selenium.get_element_text(order_now_error_message)
                print(order_now_error_message_text)
            self._selenium.wait_for_element_presence(thank_you_message)
            self._selenium.wait_for_element_intractable(thank_you_message_order_no)
            self._selenium.get_element_text(thank_you_message_order_no)
        except Exception as error:
            print(f"token_advertising_order() error: {error}")

    def token_advertising_pay(self):
        print("token_advertising_pay")
        pay_with_crypto_helio = "//span[.='Pay with crypto (Helio)']//ancestor::button"
        redirecting_loading = "//p[contains(., 'Redirecting')]"
        redirecting_page_loading = "//div[@class='helio-checkout']//*[@data-testid='loading-spinner']"
        token_advertising_heading = "//div[@class='hel-relative']/h1"
        solana_network = "//div[@class='hel-relative']//label[contains(text(), 'Solana')]"
        # pay_with = "//div[@data-testid='SelectBoxCover']/div"
        connect_wallet = "//button[@type='button']/span[.='CONNECT WALLET']"
        connect_wallet_menu = "//h2[.='Connect a Solana wallet to continue']"
        phantom_wallet = "//button//h4[.='Phantom']"
        phantom_wallet_password = "//input[@type='password']"
        unlock_button = '//button[@form="unlock-form"]'
        connect_button = "//button[.='Connect']"
        wallet_connected = "//p[.='Wallet Connected']"
        full_name = "//input[@name='fullName']"
        email = "//input[@name='email']"
        address = "//input[@name='street']"
        address_options = "//label[@for='street']/following-sibling::div//ul/li/p[text()='{0}']"
        country_dropdown = "//label[contains(., 'Country')]/parent::div//div[@data-testid='select-country']"
        country_select_option = country_dropdown + f"//ul/li/p[text()='{self.pay_country}']"
        street_select_option = f"//ul/li/p[text()='{self.pay_street_name}']"
        post_zip_code = "//input[@name='areaCode']"
        street_number = "//input[@name='streetNumber']"
        submit_button = '//button[@type="submit" and not(@disabled)]'

        try:
            # self.close_shadow_popup()
            # self.switch_screen("marketplace")
            self._selenium.wait_for_loading_to_finish(redirecting_page_loading)
            self._selenium.click_element(pay_with_crypto_helio)
            self._selenium.wait_for_loading_to_finish(redirecting_loading)
            self._selenium.wait_for_loading_to_finish(redirecting_page_loading)
            self._selenium.wait_for_element_presence(token_advertising_heading)
            self._selenium.wait_for_element_intractable(solana_network)
            self._selenium.click_element(solana_network)
            self._selenium.wait_for_loading_to_finish(redirecting_page_loading)
            self._selenium.click_element(connect_wallet)
            self._selenium.wait_for_element_intractable(connect_wallet_menu, wait_secs=5)
            self._selenium.click_element(phantom_wallet)
            self.wait_for_screen_switch(2, "Phantom Wallet Password")
            time.sleep(10)
            self.phantom_wallet_login()
            self.switch_screen("marketplace")

            if self._selenium.isElementPresent(phantom_wallet):
                self._selenium.click_element(phantom_wallet)
                time.sleep(5)
                self.switch_screen("phantom wallet password")
                # self._selenium.wait_for_element_intractable("//div[.='Enter your PIN']", wait_secs=15)
                # if self._selenium.isElementPresent("//div[.='Enter your PIN']"):
                #     self.phantom_wallet_login_2()
                #     self.switch_screen("marketplace")
                self._selenium.driver.maximize_window()
                self._selenium.wait_for_element_intractable(connect_button, 15)
                self._selenium.click_element(connect_button)
            else:
                time.sleep(5)
                self._selenium.driver.maximize_window()
                self._selenium.wait_for_element_intractable(phantom_wallet_password, wait_secs=15)
                if self._selenium.isElementPresent(phantom_wallet_password):
                    self._selenium.fill_keys_value(phantom_wallet_password, self.phantom_wallet_password)
                    self._selenium.click_element(unlock_button)
                self._selenium.wait_for_element_intractable(connect_button)
                self._selenium.click_element(connect_button)

            self.switch_screen("marketplace")
            self._selenium.wait_for_element_presence(wallet_connected)
            self._selenium.fill_keys_value(full_name, self.pay_full_name)
            self._selenium.fill_keys_value(email, self.pay_email)
            self._selenium.click_element(country_dropdown)
            self._selenium.wait_for_element_intractable(country_select_option, wait_secs=5)
            if self._selenium.isElementPresent(country_select_option):
                self._selenium.click_element(country_select_option)
            else:
                print("Country not found.")
            time.sleep(0.5)
            self._selenium.fill_keys_value(address, self.pay_address)
            self._selenium.wait_for_element_intractable(address_options.format(self.pay_address), 5)
            if self._selenium.isElementPresent(address_options.format(self.pay_address)):
                self._selenium.click_element(address_options.format(self.pay_address))
            else:
                print("Address not found.")
            time.sleep(0.5)
            self._selenium.click_element(address)
            self._selenium.fill_keys_value(address, self.pay_street_name)
            self._selenium.wait_for_element_intractable(street_select_option, 5)
            if self._selenium.isElementPresent(street_select_option):
                self._selenium.click_element(street_select_option)
            elif self._selenium.isElementPresent(street_select_option) is False:
                self._selenium.get_element(address).clear()
                self._selenium.fill_keys_value(address, self.pay_street_name)
                self._selenium.wait_for_element_intractable(street_select_option, wait_secs=5)
                if self._selenium.isElementPresent(street_select_option):
                    self._selenium.click_element(street_select_option)
                else:
                    print("Street address not found.")
            time.sleep(0.5)
            self._selenium.fill_keys_value(street_number, self.pay_street_number)
            self._selenium.fill_keys_value(post_zip_code, self.pay_post_zip_code)

            # After clicked on pay button if some more fields are visible then we will handle that in the future.
            if self._selenium.isElementPresent(submit_button):
                self._selenium.click_element(submit_button)
                time.sleep(10)
                print("Pay successfully.")
            else:
                print("Pay button is disabled, kindly verify the data.")

        except Exception as error:
            print(f"token_advertising_pay() error: {error}")

    def google_login(self):
        email_input = '//input[@type="email"]'
        password_input = '//input[@type="password"]'
        next_button = "//button//span[.='Next']"
        continue_button = "//button//span[.='Continue']"
        creds_loading = "//div[@jsname='OQ2Y6' and @class]"
        google_sign_in_heading = "//div[.='Sign in with Google']"

        try:
            if self._selenium.isElementPresent("//div[@data-authuser and @data-identifier]"):
                self._selenium.click_element("//div[@data-authuser and @data-identifier]")
                time.sleep(10)
                print("test")
                return

            if self._selenium.isElementPresent('//button[@type="submit"]'):
                self._selenium.click_element('//button[@type="submit"]')
                time.sleep(10)
                print("test")
                return

            self._selenium.wait_for_element_presence(google_sign_in_heading, 5)
            self._selenium.wait_for_element_intractable(email_input)
            self._selenium.click_element(email_input)
            self._selenium.fill_keys_value(email_input, self.google_email)
            self._selenium.click_element(next_button)
            self._selenium.wait_for_loading_to_finish(creds_loading)
            self._selenium.wait_for_element_intractable(password_input)
            self._selenium.fill_keys_value(password_input, self.google_password)
            self._selenium.click_element(next_button)
            print("test")
            # self._selenium.wait_for_loading_to_finish(creds_loading)
            # if self._selenium.isElementPresent(continue_button):
            #     self._selenium.click_element(continue_button)
            time.sleep(10)
            print(self._selenium.driver.window_handles)
            print("test2")
        except Exception as error:
            print(f"login() error: {error}")

    def switch_screen(self, switch_to=""):
        try:
            driver = self._selenium.driver
            window_handles = driver.window_handles
            window_handles_length = len(window_handles)
            if switch_to == "marketplace":
                driver.switch_to.window(window_handles[0])
            if switch_to == "phantom wallet":
                driver.switch_to.window(window_handles[1])
            if switch_to == "google auth":
                driver.switch_to.window(window_handles[2])
            if switch_to == "phantom wallet password":
                driver.switch_to.window(window_handles[1])
            return window_handles_length
        except Exception as error:
            print(f"switch_tabs() error: {error}")

    def wait_for_screen_switch(self, window_index, page_title=""):
        time_sec_wait = 180
        current_sec = 0
        while current_sec < time_sec_wait:
            time.sleep(1)
            tabs = self.switch_screen()
            tabs = list(tabs) if isinstance(tabs, (tuple, set)) else tabs
            if tabs == window_index:
                print(f"Switched to tab: {page_title}")
                return True
            else:
                current_sec += 1
        if current_sec == time_sec_wait:
            print("Max attempts reached for switching to phantom wallet tab.")
            return False


    def phantom_wallet_login_2(self):
        try:
            enter_pin = '//div[.="Enter your PIN"]'
            enter_pin_input = '//input[@type="password"]'
            continue_button = "//button[.='Continue']"
            loading_wallet = "//div[.='Loading wallet']"
            password_input ='//input[@type="password" and @name="password"]'
            confirm_password_input ='//input[@type="password" and @name="confirmPassword"]'
            agree_checkbox = '//input[@type="checkbox"]'
            continue_button_loading = continue_button + "/div"
            get_started_button = "//button[.='Get Started']"

            self._selenium.wait_for_element_presence(enter_pin)
            self._selenium.fill_keys_value(enter_pin_input, self.phantom_wallet_pin)
            self._selenium.click_element(continue_button)
            self._selenium.wait_for_loading_to_finish(loading_wallet)
            self._selenium.wait_for_element_intractable(password_input)
            self._selenium.fill_keys_value(password_input, self.phantom_wallet_password)
            self._selenium.fill_keys_value(confirm_password_input, self.phantom_wallet_password)
            self._selenium.click_element(agree_checkbox)
            self._selenium.click_element(continue_button)
            self._selenium.wait_for_loading_to_finish(continue_button_loading)
            self._selenium.wait_for_element_intractable(get_started_button)
            self._selenium.driver.close()

        except Exception as error:
            print(f"phantom_wallet_login() error: {error}")

        # self._selenium.take_screenshot_with_directory(self, directory, filename)

    def close_shadow_popup(self):
        self.switch_screen("google auth")
        shadow_host = self._selenium.get_element("chrome-signin-app", By="tag name")
        if shadow_host:
            shadow_root = self._selenium.driver.execute_script("return arguments[0].shadowRoot", shadow_host)
            dialog = shadow_root.find_element("id", "interceptDialog")
            button_container = shadow_root.find_element("id", "button-container")
            accept_button = button_container.find_element("tag name", "cr-button")
            accept_button.click()
            time.sleep(1)
            print("Popup closed!")
        else:
            print("Account popup not found")


MarketPlaceLogin()
sys.exit()

