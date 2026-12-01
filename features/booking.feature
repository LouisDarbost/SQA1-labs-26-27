Feature: Booking places on an event
  As an attendee
  I want to book places on an event
  So that I have a guaranteed place

  Scenario: Booking the last remaining places
    Given an event with 5 places
    And 4 places are already booked
    When carol books 1 place
    Then the event is fully booked
    And carol has a booking for 1 place

  Scenario: Trying to book more places than remain
    Given an event with 5 places
    And 4 places are already booked
    When carol tries to book 2 places
    Then her booking is rejected
    And 4 places are still booked
