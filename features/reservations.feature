Feature: Reserving and collecting food
  FB-10, FB-11, FB-12, FB-14, FB-15

  Background:
    Given the donor "Kirkstall Bakery" has listed "20 portions chilli"

  Scenario: A charity reserves food
    Given I am logged in as the charity "St Anne's Food Bank"
    When I reserve "20 portions chilli"
    Then "20 portions chilli" is in my upcoming pickups
    And the listing is "Reserved"

  Scenario: Two charities can't reserve the same food
    Given the charity "Hope Kitchen" has reserved "20 portions chilli"
    And I am logged in as the charity "St Anne's Food Bank"
    When I reserve "20 portions chilli"
    Then I see the message "already been reserved by someone else"
    And the food is still booked for "Hope Kitchen"

  Scenario: Cancelling puts the food back
    Given I am logged in as the charity "St Anne's Food Bank"
    And I have reserved "20 portions chilli"
    When I cancel my reservation for "20 portions chilli"
    Then the listing is "Available"
    And "20 portions chilli" is on the available food page

  Scenario: Expired food can't be reserved
    Given the deadline for "20 portions chilli" has passed
    And I am logged in as the charity "St Anne's Food Bank"
    When I reserve "20 portions chilli"
    Then I see the message "This listing has expired"
    And the listing is "Expired"

  Scenario: The donor marks food as collected
    Given the charity "Hope Kitchen" has reserved "20 portions chilli"
    And I am logged in as the donor "Kirkstall Bakery"
    When I mark "20 portions chilli" as collected
    Then the listing is "Collected"

  Scenario: Food can't be collected after its deadline
    Given the charity "Hope Kitchen" has reserved "20 portions chilli"
    And the deadline for "20 portions chilli" has passed
    And I am logged in as the donor "Kirkstall Bakery"
    When I mark "20 portions chilli" as collected
    Then I see the message "has expired"
    And the listing is not "Collected"
