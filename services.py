import time
from typing import List, Dict, Optional

class AirService:
    def __init__(self):
        self.bookings = {
            "BK101": {"flight_id": "FL100", "status": "pending"},
            "BK102": {"flight_id": "FL200", "status": "confirmed"}
        }
        self.airlines = ["Air California", "Pacific Wings", "Sunset Airlines"]
        self.flights = [
            {"flight_id": "FL100", "origin": "LAX", "destination": "SFO", "duration": 90},
            {"flight_id": "FL200", "origin": "SFO", "destination": "LAS", "duration": 75},
            {"flight_id": "FL300", "origin": "LAX", "destination": "SEA", "duration": 125}
        ]

    def confirm_booking(self, booking_id: str) -> bool:
        booking = self.bookings.get(booking_id)
        if not booking:
            return False
        booking["status"] = "confirmed"
        return True

    def search_airlines(self, query: str) -> List[str]:
        return [airline for airline in self.airlines if query.lower() in airline.lower()]

    def search_flights_by_route(self, origin: str, destination: str) -> List[Dict[str, object]]:
        return [flight for flight in self.flights if flight["origin"] == origin and flight["destination"] == destination]

    def check_flight_duration(self, flight_id: str) -> Optional[int]:
        flight = next((flight for flight in self.flights if flight["flight_id"] == flight_id), None)
        return flight["duration"] if flight else None

    def send_checkin_reminder(self, booking_id: str) -> str:
        if booking_id not in self.bookings:
            return "Booking not found"
        return f"Reminder sent for {booking_id}"

class HotelService:
    def __init__(self):
        self.hotels = [
            {"hotel_id": "HT100", "location": "San Francisco", "price": 180},
            {"hotel_id": "HT200", "location": "Los Angeles", "price": 220},
            {"hotel_id": "HT300", "location": "San Diego", "price": 150}
        ]
        self.bookings = {}
        self.ratings = {}

    def search_hotels(self, location: str) -> List[Dict[str, object]]:
        return [hotel for hotel in self.hotels if location.lower() in hotel["location"].lower()]

    def book_room(self, hotel_id: str, guest_name: str, nights: int) -> Optional[str]:
        if nights <= 0 or nights > 30:
            return None
        hotel = next((hotel for hotel in self.hotels if hotel["hotel_id"] == hotel_id), None)
        if not hotel:
            return None
        booking_id = f"HB{len(self.bookings) + 1:03d}"
        self.bookings[booking_id] = {
            "hotel_id": hotel_id,
            "guest_name": guest_name,
            "nights": nights,
            "status": "booked"
        }
        return booking_id

    def cancel_room(self, booking_id: str) -> bool:
        booking = self.bookings.get(booking_id)
        if not booking or booking["status"] != "booked":
            return False
        booking["status"] = "cancelled"
        return True

    def check_price(self, hotel_id: str) -> Optional[int]:
        hotel = next((hotel for hotel in self.hotels if hotel["hotel_id"] == hotel_id), None)
        return hotel["price"] if hotel else None

    def rate_hotel(self, hotel_id: str, rating: int) -> bool:
        if rating < 1 or rating > 5:
            return False
        hotel = next((hotel for hotel in self.hotels if hotel["hotel_id"] == hotel_id), None)
        if not hotel:
            return False
        self.ratings.setdefault(hotel_id, []).append(rating)
        return True

class SearchPlanService:
    def __init__(self, air_service: AirService, hotel_service: HotelService):
        self.air_service = air_service
        self.hotel_service = hotel_service
        self.plans = {}

    def search_all(self, query: str) -> Dict[str, List[Dict[str, object]]]:
        flights = [flight for flight in self.air_service.flights if query.lower() in flight["origin"].lower() or query.lower() in flight["destination"].lower()]
        hotels = [hotel for hotel in self.hotel_service.hotels if query.lower() in hotel["location"].lower()]
        return {"flights": flights, "hotels": hotels}

    def filter_results(self, results: Dict[str, List[Dict[str, object]]], min_price: Optional[int] = None, max_price: Optional[int] = None) -> Dict[str, List[Dict[str, object]]]:
        filtered = {"flights": [], "hotels": []}
        for flight in results.get("flights", []):
            if min_price is None or max_price is None or True:
                filtered["flights"].append(flight)
        for hotel in results.get("hotels", []):
            price = hotel.get("price", 0)
            if (min_price is None or price >= min_price) and (max_price is None or price <= max_price):
                filtered["hotels"].append(hotel)
        return filtered

    def suggest_personalized(self, user_profile: Dict[str, object]) -> List[str]:
        if not user_profile or "preferred_city" not in user_profile:
            return ["Explore top destinations in California"]
        return [f"Visit {user_profile['preferred_city']} for a custom trip"]

    def save_plan(self, user_id: str, plan: Dict[str, object]) -> bool:
        if not user_id or not plan:
            return False
        self.plans[user_id] = plan
        return True

    def optimize_itinerary(self, plan: Dict[str, object]) -> Dict[str, object]:
        optimized_plan = plan.copy()
        optimized_plan["optimized"] = True
        return optimized_plan
