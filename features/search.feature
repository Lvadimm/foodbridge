Feature: Finding available food
  FB-08, FB-09

  Background:
    Given these listings are available
      | title         | category  | postcode |
      | Sourdough     | bakery    | LS6 1AB  |
      | Bread rolls   | bakery    | M1 1AA   |
      | Bread pudding | prepared  | LS6 2CD  |

  Scenario Outline: A charity narrows down the list
    When I search with "<search>"
    Then I only see "<results>"

    Examples:
      | search                  | results                  |
      | q=bread                 | Bread rolls, Bread pudding |
      | area=LS6                | Sourdough, Bread pudding |
      | category=bakery         | Sourdough, Bread rolls   |
      | q=bread&category=bakery | Bread rolls              |

  Scenario: Reserved food is left out of the results
    Given the charity "Hope Kitchen" has reserved "Sourdough"
    When I search with "category=bakery"
    Then I only see "Bread rolls"
