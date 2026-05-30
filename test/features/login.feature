Feature: Login Functionality

  Scenario: Successful Login
    Given user opens SauceDemo website
    When user enters valid username and password
    Then user should login successfully

  Scenario: Invalid Login
    Given user opens SauceDemo website
    When user enters invalid username and password
    Then error message should be displayed