Feature: Registration and role-based login
  FB-02, FB-03, FB-04

  Scenario: A food donor registers and logs in
    Given I am a visitor
    When I register as a donor called "Kirkstall Bakery"
    And I log in with the account I just made
    Then I see the "Donor dashboard"

  Scenario: A charity registers and logs in
    Given I am a visitor
    When I register as a recipient called "St Anne's Food Bank"
    And I log in with the account I just made
    Then I see the "Charity dashboard"

  Scenario: A charity can't open the donor pages
    Given I am logged in as the charity "St Anne's Food Bank"
    When I open the new listing page
    Then I am told I don't have access

  Scenario: The wrong password is refused
    Given the donor "Kirkstall Bakery" has an account
    When they log in with the wrong password
    Then I see the message "Email or password is incorrect"
