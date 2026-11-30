from selenium.webdriver.common.by import By

class BackToApplLoginScreen:
    __menu="//button[@id='react-burger-menu-btn']"
    __DCatlog='//*[@id="dynamic_catalog_sidebar_link"]'
    __Spinnr="//a[contains(text(),'Spinner')]"
    __getpageTitle="//span[contains(text(),'Dynamic Catalog - Spinner')]"
    __menuAgain="//button[@id='react-burger-menu-btn']"
    __logoutAppl="//a[contains(text(),'Logout')]"

    def __init__(self,driver):
        self.driver=driver

    def click_Menu(self):
        self.driver.find_element(By.XPATH,self.__menu).click()

    def click_Dcatlog(self):
        self.driver.find_element(By.XPATH,self.__DCatlog).click()

    def click_spinnr(self):
        self.driver.find_element(By.XPATH,self.__Spinnr).click()

    def check_pageTitle(self):
        title=self.driver.find_element(By.XPATH,self.__getpageTitle).text
        return title

    def click_menuAgain(self):
        self.driver.find_element(By.XPATH,self.__menuAgain).click()

    def click_logoutBtn(self):
        self.driver.find_element(By.XPATH,self.__logoutAppl).click()



