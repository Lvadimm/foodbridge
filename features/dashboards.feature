Feature: Dashboards
  FB-16, FB-17

  Background:
    Given the donor "Kirkstall Bakery" has listed "Sourdough"
    And the donor "Kirkstall Bakery" has listed "Bagels"
    And the charity "Hope Kitchen" has reserved "Bagels"

  Scenario: A donor sees active listings and booked collections
    Given I am logged in as the donor "Kirkstall Bakery"
    When I open my dashboard
    Then "Sourdough" is under still available
    And "Bagels" is under booked collections

  Scenario: A charity sees only its own pickups
    Given I am logged in as the charity "Hope Kitchen"
    When I open my dashboard
    Then "Bagels" is in my upcoming pickups
    And "Sourdough" is not in my upcoming pickups
