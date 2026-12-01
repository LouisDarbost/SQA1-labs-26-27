"""Scenarios from features/booking.feature, written as Given / When / Then."""

from conftest import login, make_user

from app.models import Booking, User


def given_places_already_booked(client, event, places):
    login(client, "bob")
    client.post(f"/events/{event.id}/book", data={"party_size": str(places)})


def when_user_books(client, event, username, places):
    make_user(username)
    login(client, username)
    client.post(f"/events/{event.id}/book", data={"party_size": str(places)})


def places_booked(event):
    return sum(b.party_size for b in Booking.query.filter_by(event_id=event.id))


def bookings_for(username):
    user = User.query.filter_by(username=username).one()
    return Booking.query.filter_by(user_id=user.id).all()


def test_booking_the_last_remaining_places(client, alice, bob, event):
    # Given an event with 5 places
    assert event.capacity == 5
    # And 4 places are already booked
    given_places_already_booked(client, event, 4)
    # When carol books 1 place
    when_user_books(client, event, "carol", 1)
    # Then the event is fully booked
    assert places_booked(event) == event.capacity
    # And carol has a booking for 1 place
    assert [b.party_size for b in bookings_for("carol")] == [1]


def test_trying_to_book_more_places_than_remain(client, alice, bob, event):
    # Given an event with 5 places
    assert event.capacity == 5
    # And 4 places are already booked
    given_places_already_booked(client, event, 4)
    # When carol tries to book 2 places
    when_user_books(client, event, "carol", 2)
    # Then her booking is rejected
    assert bookings_for("carol") == []
    # And 4 places are still booked
    assert places_booked(event) == 4
