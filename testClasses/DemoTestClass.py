import time
import pytest

from pageClasses.Home import SwagLabHomePage
from utilityClasses.UtilityFile import CommonFunction
from pageClasses.CheckoutYouInfo import SwagLabCheckoutYourInfoPage
from pageClasses.CheckoutOverview import SwagLabCheckoutOverviewPage
from pageClasses.CheckoutComplete import SwagLabCheckoutCompletePage
from pageClasses.YourCart import SwagLabYouCartPage

class Test_DemoTestClass:

    @pytest.mark.sanity
    def test_TC1_LoginApplication(self,openBrowser):
        driver=openBrowser
        CommonFunction.loginToApp(driver)

        HomeObj=SwagLabHomePage(driver)
        HomeObj.getLogoText()
        HomeObj.getBackpackProductName()
        HomeObj.getAllProductSize()
        HomeObj.getBackpackProductPrice()
        HomeObj.getAllProductPrice()
        HomeObj.clickOnAddToCartButton()
        HomeObj.clickOnCartLink()

        checkoutObj=SwagLabYouCartPage(driver)
        checkoutObj.clickOnCheckoutButton()


        infoObj=SwagLabCheckoutYourInfoPage(driver)
        infoObj.enterFirstname(CommonFunction.getDataFromExcel(8,1))
        infoObj.enterLastname(CommonFunction.getDataFromExcel(8,2))
        infoObj.enterPostalCode(CommonFunction.getDataFromExcel(8,3))
        infoObj.clickOnContinuetButton()

        overviewObj=SwagLabCheckoutOverviewPage(driver)
        overviewObj.clickOnFinishButton()

        completeObj=SwagLabCheckoutCompletePage(driver)
        completeObj.getOrderPlacedMsg()

        time.sleep(5)
        driver.close()