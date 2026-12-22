Feature: Admin oversight and donation report
  FB-18, FB-19

  Background:
    Given the donor "Kirkstall Bakery" has listed "Sourdough"
    And the donor "Kirkstall Bakery" has listed "Bagels"
    And "Bagels" has been collected by "Hope Kitchen"
    And I am logged in as an admin

  Scenario: The report counts donations by status
    When I open the donation report
    Then the report shows 2 listings, 1 of them "Collected"

  Scenario: The report downloads as a CSV file
    When I download the donation report
    Then the file lists "Sourdough" and "Bagels"

  Scenario: A suspended account can't log in
    When I suspend "Kirkstall Bakery"
    And "Kirkstall Bakery" tries to log in
    Then I see the message "This account has been suspended"
