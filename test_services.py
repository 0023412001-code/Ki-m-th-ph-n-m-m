import time
import unittest
from services import AirService, HotelService, SearchPlanService

class TestAirService(unittest.TestCase):
    def setUp(self):
        self.air = AirService()

    def test_confirm_booking_valid(self):
        self.assertTrue(self.air.confirm_booking("BK101"))
        self.assertEqual(self.air.bookings["BK101"]["status"], "confirmed")

    def test_search_airlines_found(self):
        airlines = self.air.search_airlines("Air")
        self.assertIn("Air California", airlines)
        self.assertGreaterEqual(len(airlines), 1)

    def test_search_flights_by_route(self):
        flights = self.air.search_flights_by_route("LAX", "SFO")
        self.assertEqual(len(flights), 1)
        self.assertEqual(flights[0]["flight_id"], "FL100")

    def test_check_flight_duration_existing(self):
        duration = self.air.check_flight_duration("FL200")
        self.assertEqual(duration, 75)

    def test_send_checkin_reminder_valid(self):
        message = self.air.send_checkin_reminder("BK102")
        self.assertEqual(message, "Reminder sent for BK102")

    def test_confirm_booking_invalid_negative(self):
        self.assertFalse(self.air.confirm_booking("INVALID"))

class TestHotelService(unittest.TestCase):
    def setUp(self):
        self.hotel = HotelService()

    def test_search_hotels_valid(self):
        hotels = self.hotel.search_hotels("San")
        self.assertTrue(any("San Francisco" in hotel["location"] for hotel in hotels))

    def test_book_room_valid(self):
        booking_id = self.hotel.book_room("HT100", "Alice", 2)
        self.assertIsNotNone(booking_id)
        self.assertIn(booking_id, self.hotel.bookings)

    def test_cancel_room_valid(self):
        booking_id = self.hotel.book_room("HT200", "Bob", 3)
        self.assertTrue(self.hotel.cancel_room(booking_id))
        self.assertEqual(self.hotel.bookings[booking_id]["status"], "cancelled")

    def test_check_price_valid(self):
        price = self.hotel.check_price("HT300")
        self.assertEqual(price, 150)

    def test_rate_hotel_valid(self):
        self.assertTrue(self.hotel.rate_hotel("HT100", 5))
        self.assertIn(5, self.hotel.ratings["HT100"])

    def test_book_room_invalid_negative(self):
        self.assertIsNone(self.hotel.book_room("HT100", "Carol", 0))

class TestSearchPlanService(unittest.TestCase):
    def setUp(self):
        self.air = AirService()
        self.hotel = HotelService()
        self.search = SearchPlanService(self.air, self.hotel)

    def test_search_all_valid(self):
        results = self.search.search_all("LAX")
        self.assertIn("flights", results)
        self.assertIn("hotels", results)

    def test_filter_results_no_match(self):
        results = {"flights": [], "hotels": []}
        filtered = self.search.filter_results(results, min_price=500, max_price=600)
        self.assertEqual(filtered["hotels"], [])
        self.assertEqual(filtered["flights"], [])

    def test_suggest_personalized_with_profile(self):
        suggestions = self.search.suggest_personalized({"preferred_city": "San Diego"})
        self.assertEqual(suggestions, ["Visit San Diego for a custom trip"])

    def test_save_plan_valid(self):
        plan = {"itinerary": ["LAX -> SFO"]}
        self.assertTrue(self.search.save_plan("user1", plan))
        self.assertIn("user1", self.search.plans)

    def test_optimize_itinerary_valid(self):
        plan = {"itinerary": ["LAX -> SFO"]}
        result = self.search.optimize_itinerary(plan)
        self.assertTrue(result.get("optimized"))

    def test_search_all_boundaries(self):
        results = self.search.search_all("ZZZ")
        self.assertEqual(results["flights"], [])
        self.assertEqual(results["hotels"], [])

    def test_search_all_performance(self):
        start = time.perf_counter()
        for _ in range(1000):
            self.search.search_all("LAX")
        elapsed = time.perf_counter() - start
        self.assertLess(elapsed, 0.5, f"Search should complete quickly, took {elapsed:.3f}s")

    def test_optimize_itinerary_performance(self):
        plan = {"itinerary": ["LAX -> SFO"] * 50}
        start = time.perf_counter()
        _ = self.search.optimize_itinerary(plan)
        elapsed = time.perf_counter() - start
        self.assertLess(elapsed, 0.05, f"Optimization should be fast, took {elapsed:.3f}s")

    def test_search_all_large_batch_performance(self):
        start = time.perf_counter()
        for _ in range(2000):
            self.search.search_all("LAX")
        elapsed = time.perf_counter() - start
        self.assertLess(elapsed, 1.0, f"Large search batch should complete quickly, took {elapsed:.3f}s")

    # def test_intentional_fail_search_results(self):
    #     results = self.search.search_all("LAX")
    #     self.assertGreater(len(results["flights"]), 10, "Intentional fail: expecting more than 10 flights")

if __name__ == "__main__":
    unittest.main()
