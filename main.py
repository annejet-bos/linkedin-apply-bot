from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time
import os
from dotenv import load_dotenv

load_dotenv()

# Keep Chrome browser open after program finishes
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)

URL = "https://www.linkedin.com/jobs/search/?currentJobId=4268332306&f_LF=f_AL&geoId=100467493&keywords=Data-analist&origin=JOB_SEARCH_PAGE_KEYWORD_AUTOCOMPLETE&refresh=true"
EMAIL = os.getenv('EMAIL')
PASSWORD = os.getenv('PASSWORD')
PHONENUMBER = os.getenv('PHONE_NUMBER')


driver = webdriver.Chrome(options= chrome_options)
driver.get(URL)
driver.maximize_window()
time.sleep(5)

# -------------------------------------- Click on the sign in button ---------------------------------------------
close_sign_in = driver.find_element(By.XPATH, '/html/body/div[6]/div/div/section/button')
close_sign_in.click()

time.sleep(2)

sign_in = driver.find_element(By.XPATH, '/html/body/div[3]/header/nav/div/a[2]')
sign_in.click()

time.sleep(2)
# sign_in_button = driver.find_element(By.CSS_SELECTOR, '.sign-in-modal button')
# time.sleep(5)
# sign_in_button.click()

# ----------------------------- Put in the email and password and sign in --------------------------------------
email_input = driver.find_element(By.ID, 'username')
email_input.send_keys(EMAIL)

password_input = driver.find_element(By.ID, 'password')
password_input.send_keys(PASSWORD)

second_sign_in = driver.find_element(By.XPATH, '//*[@id="organic-div"]/form/div[4]/button')
second_sign_in.click()


# --------------------------------------------- Apply for the first job ------------------------------------------
time.sleep(1.5)
# easy_apply_button = driver.find_element(By.ID, 'jobs-apply-button-id')
# easy_apply_button.click()
#
# phone_number_input = driver.find_element(By.ID, 'single-line-text-form-component-formElement-urn-li-jobs-applyformcommon-easyApplyFormElement-4268332306-14487046089-phoneNumber-nationalNumber')
# if phone_number_input.text =="":
#     phone_number_input.send_keys(PHONENUMBER)
#
# apply_button = driver.find_element(By.CSS_SELECTOR, '.ph5 button')
# apply_button.click()
#
# # CV is already uploaded -> click on control
#
# control_button = driver.find_element(By.XPATH, '/html/body/div[4]/div/div/div[2]/div/div[2]/form/footer/div[2]/button[2]')
# control_button.click()
#
# # Send application
# send_application = driver.find_element(By.XPATH, '/html/body/div[4]/div/div/div[2]/div/div[2]/div/footer/div[3]/button[2]')
# send_application.click()


# --------------------------------------------- Apply for all jobs ------------------------------------------
def abort_application():
    # Click Close Button
    close_button = driver.find_element(by=By.CLASS_NAME, value="artdeco-modal__dismiss")
    close_button.click()

    time.sleep(2)
    # Click Discard Button
    discard_button = driver.find_elements(by=By.CLASS_NAME, value="artdeco-modal__confirm-dialog-btn")[1]
    discard_button.click()


all_listings = driver.find_elements(By.CSS_SELECTOR, '.job-card-container--clickable')
# Apply for Jobs
for listing in all_listings:
    print("Opening Listing")
    listing.click()
    time.sleep(2)
    try:
        # Click Apply Button
        apply_button = driver.find_element(by=By.CSS_SELECTOR, value=".jobs-s-apply button")
        apply_button.click()

        # Insert Phone Number
        # Find an <input> element where the id contains phoneNumber
        time.sleep(5)

        # Check the Submit Button
        submit_button = driver.find_element(by=By.CSS_SELECTOR, value='.ph5 button')
        if submit_button.get_attribute("data-control-name") == "continue_unify":
            abort_application()
            print("Complex application, skipped.")
            continue
        else:
            # Click Submit Button
            print("Submitting job application")
            control_button = driver.find_element(By.XPATH,'/html/body/div[4]/div/div/div[2]/div/div[2]/form/footer/div[2]/button[2]')
            control_button.click()

            send_application = driver.find_element(By.XPATH,'/html/body/div[4]/div/div/div[2]/div/div[2]/div/footer/div[3]/button[2]')
            send_application.click()

        time.sleep(2)
        # Click Close Button
        close_button = driver.find_element(by=By.CLASS_NAME, value="artdeco-modal__dismiss")
        close_button.click()

    except NoSuchElementException:
        abort_application()
        print("No application button, skipped.")
        continue

time.sleep(5)
driver.quit()
