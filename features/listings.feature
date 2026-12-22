Feature: Surplus food listings
  FB-06, FB-07, FB-13

  Background:
    Given I am logged in as the donor "Kirkstall Bakery"

  Scenario: A donor lists surplus food
    When I list "12 loaves sourdough" for collection in 6 hours
    Then "12 loaves sourdough" is on the available food page
    And its status is "Available"

  Scenario: A deadline in the past is refused
    When I list "Yesterday's rolls" with a deadline that has already passed
    Then I see the message "The collection deadline must be in the future"
    And "Yesterday's rolls" is not on the available food page

  Scenario: A donor edits a listing nobody has reserved
    Given I have listed "Veg box"
    When I rename "Veg box" to "Large veg box"
    Then "Large veg box" is on the available food page

  Scenario: A reserved listing can't be edited
    Given I have listed "Veg box"
    And the charity "Hope Kitchen" has reserved "Veg box"
    When I rename "Veg box" to "Large veg box"
    Then I see the message "can no longer be changed"
    And the listing is still called "Veg box"

  Scenario: A donor withdraws a listing nobody has reserved
    Given I have listed "Veg box"
    When I withdraw "Veg box"
    Then "Veg box" is not on the available food page
