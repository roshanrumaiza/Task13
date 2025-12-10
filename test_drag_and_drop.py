from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

#create a function for positive scenario also using try except finally block
def test_drag_and_drop_valid():
    try:
        #options is used to set the browser, such as adding argument to open the browser in incognito mode, maximizing the browser window
        options = Options()

        #adding argument using options
        options.add_argument('--incognito')

        #adding the argument to maximize the chrome window
        options.add_argument('--start-maximized')

        #setting the browser capabilities for selenium Grid to know on which browser to run the script
        options.set_capability('browserName','chrome')

        #opening the remote server(selenium Grid) using the URL http://192.168.1.40:4444
        driver = webdriver.Remote(command_executor="http://192.168.1.40:4444", options=options)


        #setting implicit wait time for 2 seconds  for finding the element
        driver.implicitly_wait(2)

        #actions is used to perform the mouse action such as drag and drop
        actions = ActionChains(driver)

        #open the required URL
        driver.get('https://jqueryui.com/droppable/')

        #switch to iframe
        iframe=driver.find_element(By.CLASS_NAME,'demo-frame')
        driver.switch_to.frame(iframe)

        #locate the element to be dragged,using Xpath locater
        drag_ = driver.find_element(By.XPATH,"//div[@id='draggable']")

        #moving the cursor to the element to be dragged
        actions.move_to_element(drag_)

        #loacte the element using Xpath locater to which the drop has to be done
        drop_ = driver.find_element(By.XPATH,"//div[@id='droppable']")

        #performing drag and drop using actions
        actions.drag_and_drop(source=drag_, target=drop_).perform()

        #find the message that appears when the drop is successful
        message = driver.find_element(By.XPATH, "//div[@id='droppable']/p")

        #chceking the actual and expected message using assert
        assert message.text=='Dropped!','Drag and drop is not done'

        #print statement
        print("Drag and drop of the white rectangular box into the yellow rectangular box is successful")

    #handling error
    except Exception as e:
        print(e)

    finally:
        driver.quit()

#creating function for testing negative scenario
def test_drag_and_drop_invalid():

    try:
        # options is used to set the browser, such as adding argument to open the browser in incognito mode, maximizing the browser window
        options = Options()

        # adding argument using options
        options.add_argument('--incognito')

        # adding the argument to maximize the chrome window
        options.add_argument('start-maximized')

        # setting the browser capabilities for selenium Grid to know on which browser to run the script
        options.set_capability('browserName','chrome')

        #opening the remote server(selenium Grid) using the URL http://192.168.1.40:4444
        driver = webdriver.Remote(command_executor="http://192.168.1.40:4444", options=options)

        #setting implicit wait time for 2 seconds  for finding the element
        driver.implicitly_wait(2)

        #actions is used to perform the mouse action such as drag and drop
        actions = ActionChains(driver)

        #opening the required URL
        driver.get('https://jqueryui.com/droppable/')

        #switch to iframe
        iframe=driver.find_element(By.CLASS_NAME,'demo-frame')
        driver.switch_to.frame(iframe)

        #find the wrong element to be dragged using Xpath locater
        drag_ = driver.find_element(By.XPATH, "//div[@id='droppable']/p")

        #moving the cursor to the element to be dragged
        actions.move_to_element(drag_)

        #find the location to where the element to be dropped
        drop_ = driver.find_element(By.XPATH,"//div[@id='droppable']")

        #perform drag and drop action
        actions.drag_and_drop(source=drag_, target=drop_).perform()

        #find the message in the location where drop has to be done
        message=driver.find_element(By.XPATH,"//div[@id='droppable']/p")

        #chcek the text that displays using assert ,to confirm if the test case behaves as expected
        assert message.text!='Dropped!','Wrong element should not be dropped'

        #print statement
        print("Test passed!Drag and drop not successful")

    #handling error
    except Exception as e:
        print(e)

    #closing the browser
    finally:
        driver.quit()