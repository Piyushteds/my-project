import json
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
import math

@dataclass
class Activity:
    name: str
    cost_per_person: float
    duration_hours: float
    category: str  # sightseeing, adventure, cultural, relaxation, food
    location: str
    description: str
    best_time: str  # morning, afternoon, evening

@dataclass
class Accommodation:
    name: str
    cost_per_night: float
    type: str  # hotel, hostel, homestay, resort
    rating: float
    location: str

@dataclass
class Transportation:
    mode: str  # flight, train, bus, taxi, metro
    cost: float
    duration_hours: float
    description: str

@dataclass
class Meal:
    type: str  # breakfast, lunch, dinner
    cost_per_meal: float
    cuisine: str
    location: str

class IndianTravelPlanner:
    def __init__(self):
        self.initialize_data()
        self.exchange_rate = 83.0  # USD to INR
        
    def initialize_data(self):
        """Initialize Indian-specific travel data"""
        self.indian_cities = {
            'delhi': {
                'activities': [
                    Activity("Red Fort", 50, 3, "cultural", "Old Delhi", 
                            "Historical fort built by Mughal emperor Shah Jahan", "morning"),
                    Activity("Qutub Minar", 40, 2, "historical", "Mehrauli", 
                            "UNESCO World Heritage Site, tallest brick minaret", "afternoon"),
                    Activity("India Gate", 0, 1, "sightseeing", "Central Delhi", 
                            "War memorial arch", "evening"),
                    Activity("Lotus Temple", 0, 2, "spiritual", "Kalkaji", 
                            "Baháʼí House of Worship shaped like lotus", "morning"),
                    Activity("Chandni Chowk Food Tour", 800, 4, "food", "Old Delhi", 
                            "Street food tasting tour", "evening"),
                    Activity("Akshardham Temple", 100, 4, "cultural", "East Delhi", 
                            "Modern Hindu temple complex", "afternoon"),
                    Activity("Humayun's Tomb", 40, 2, "historical", "Nizamuddin", 
                            "Mughal architecture inspiration for Taj Mahal", "morning"),
                    Activity("Dilli Haat", 30, 3, "shopping", "INA", 
                            "Open-air food plaza and craft bazaar", "evening"),
                ],
                'accommodations': [
                    Accommodation("Budget Hotel Paharganj", 1500, "hotel", 3.2, "Central Delhi"),
                    Accommodation("Mid-range Hotel Connaught Place", 3500, "hotel", 4.1, "Central Delhi"),
                    Accommodation("Luxury Hotel Delhi", 8000, "hotel", 4.7, "Central Delhi"),
                    Accommodation("Hostel in Hauz Khas", 800, "hostel", 4.0, "South Delhi"),
                    Accommodation("Homestay in GK", 2000, "homestay", 4.3, "South Delhi"),
                ],
                'transportation': [
                    Transportation("Metro", 60, 0.5, "Efficient public transport"),
                    Transportation("Auto Rickshaw", 150, 0.5, "Local three-wheeler"),
                    Transportation("Taxi", 300, 0.5, "Air-conditioned cab"),
                    Transportation("Hop-on Hop-off Bus", 500, 4, "Tourist bus covering major attractions"),
                ],
                'meals': [
                    Meal("breakfast", 150, "North Indian", "Local Dhaba"),
                    Meal("lunch", 300, "Multi-cuisine", "Mid-range Restaurant"),
                    Meal("dinner", 400, "Specialty", "Fine Dining"),
                    Meal("street_food", 100, "Local Delicacies", "Street Vendor"),
                ]
            },
            'mumbai': {
                'activities': [
                    Activity("Gateway of India", 0, 1, "historical", "Colaba", 
                            "Historical arch monument", "morning"),
                    Activity("Elephanta Caves", 200, 5, "cultural", "Elephanta Island", 
                            "UNESCO World Heritage rock-cut caves", "day"),
                    Activity("Marine Drive", 0, 2, "sightseeing", "South Mumbai", 
                            "3.6km long promenade along coast", "evening"),
                    Activity("Siddhivinayak Temple", 0, 1.5, "spiritual", "Prabhadevi", 
                            "Famous Ganesha temple", "morning"),
                    Activity("Bollywood Studio Tour", 1500, 4, "entertainment", "Goregaon", 
                            "Behind the scenes of Bollywood", "afternoon"),
                    Activity("Colaba Causeway Shopping", 500, 3, "shopping", "Colaba", 
                            "Street shopping and bargaining", "evening"),
                    Activity("Sanjay Gandhi National Park", 100, 4, "nature", "Borivali", 
                            "Largest park in Mumbai with tigers", "morning"),
                    Activity("Juhu Beach", 0, 2, "relaxation", "Juhu", 
                            "Famous beach with street food", "evening"),
                ],
                'accommodations': [
                    Accommodation("Budget Hotel Colaba", 1800, "hotel", 3.5, "South Mumbai"),
                    Accommodation("Mid-range Hotel Bandra", 4000, "hotel", 4.2, "Bandra"),
                    Accommodation("Luxury Hotel Marine Drive", 9000, "hotel", 4.8, "Marine Drive"),
                    Accommodation("Hostel in Andheri", 900, "hostel", 4.1, "Andheri"),
                ],
                'transportation': [
                    Transportation("Local Train", 40, 1, "Mumbai's lifeline"),
                    Transportation("Taxi", 350, 0.5, "Black & yellow cabs"),
                    Transportation("Auto Rickshaw", 200, 0.5, "Local transport"),
                    Transportation("Metro", 50, 0.5, "New metro lines"),
                ],
                'meals': [
                    Meal("breakfast", 200, "Parsi/Maharashtrian", "Irani Cafe"),
                    Meal("lunch", 350, "Coastal", "Seafood Restaurant"),
                    Meal("dinner", 450, "Multi-cuisine", "Fine Dining"),
                    Meal("street_food", 150, "Mumbai Street Food", "Beach Vendors"),
                ]
            },
            'goa': {
                'activities': [
                    Activity("Beach Hopping North Goa", 500, 8, "beach", "North Goa", 
                            "Visit Calangute, Baga, Anjuna beaches", "day"),
                    Activity("Dudhsagar Waterfalls", 800, 10, "adventure", "Goa-Karnataka Border", 
                            "Majestic waterfalls with jeep safari", "day"),
                    Activity("Old Goa Churches", 0, 4, "historical", "Old Goa", 
                            "UNESCO World Heritage churches", "morning"),
                    Activity("Water Sports at Baga", 2000, 3, "adventure", "Baga Beach", 
                            "Parasailing, jet skiing, banana ride", "day"),
                    Activity("Spice Plantation Tour", 600, 4, "cultural", "Ponda", 
                            "Tour of organic spice farms", "morning"),
                    Activity("Cruise on Mandovi River", 800, 2, "entertainment", "Panaji", 
                            "Sunset cruise with cultural show", "evening"),
                    Activity("Anjuna Flea Market", 300, 4, "shopping", "Anjuna", 
                            "Wednesday flea market shopping", "day"),
                    Activity("Casino Experience", 2500, 5, "entertainment", "Panaji", 
                            "Offshore casino with games", "night"),
                ],
                'accommodations': [
                    Accommodation("Beach Hut", 1200, "hostel", 3.8, "Anjuna"),
                    Accommodation("Mid-range Hotel", 3500, "hotel", 4.0, "Calangute"),
                    Accommodation("Beach Resort", 7000, "resort", 4.5, "Candolim"),
                    Accommodation("Luxury Villa", 12000, "villa", 4.7, "Morjim"),
                    Accommodation("Homestay", 2000, "homestay", 4.2, "Panaji"),
                ],
                'transportation': [
                    Transportation("Scooter Rental", 400, 24, "Daily scooter rental"),
                    Transportation("Taxi", 500, 1, "Point to point taxi"),
                    Transportation("Local Bus", 50, 1, "Kadamba buses"),
                ],
                'meals': [
                    Meal("breakfast", 180, "Goan/Continental", "Beach Shack"),
                    Meal("lunch", 350, "Seafood", "Beach Restaurant"),
                    Meal("dinner", 500, "Goan Special", "Specialty Restaurant"),
                    Meal("street_food", 120, "Local Snacks", "Beach Vendors"),
                ]
            },
            'jaipur': {
                'activities': [
                    Activity("Amber Fort", 200, 4, "historical", "Amber", 
                            "Majestic fort with elephant ride option", "morning"),
                    Activity("Hawa Mahal", 50, 1, "architectural", "Jaipur", 
                            "Palace of Winds with honeycomb structure", "morning"),
                    Activity("City Palace", 300, 3, "cultural", "Jaipur", 
                            "Royal residence and museum", "afternoon"),
                    Activity("Jantar Mantar", 50, 2, "historical", "Jaipur", 
                            "Astronomical observatory", "morning"),
                    Activity("Shopping at Johari Bazaar", 1000, 3, "shopping", "Pink City", 
                            "Traditional jewelry and textiles", "evening"),
                    Activity("Chokhi Dhani Village", 600, 5, "cultural", "Tonk Road", 
                            "Ethnic village resort with cultural shows", "evening"),
                    Activity("Nahargarh Fort", 50, 3, "sightseeing", "Jaipur", 
                            "Hilltop fort with city view", "evening"),
                    Activity("Elephant Sanctuary Visit", 800, 4, "nature", "Jaipur", 
                            "Ethical elephant interaction", "morning"),
                ],
                'accommodations': [
                    Accommodation("Heritage Haveli", 2500, "hotel", 4.0, "Old City"),
                    Accommodation("Budget Hotel", 1200, "hotel", 3.5, "MI Road"),
                    Accommodation("Luxury Palace Hotel", 8500, "hotel", 4.7, "Civil Lines"),
                    Accommodation("Homestay", 1800, "homestay", 4.3, "C-Scheme"),
                ],
                'transportation': [
                    Transportation("Auto Rickshaw", 200, 0.5, "Local transport"),
                    Transportation("Taxi", 400, 0.5, "Point to point"),
                    Transportation("Cycle Rickshaw", 100, 1, "Traditional transport in old city"),
                ],
                'meals': [
                    Meal("breakfast", 150, "Rajasthani", "Local Restaurant"),
                    Meal("lunch", 300, "Rajasthani Thali", "Traditional Restaurant"),
                    Meal("dinner", 400, "Royal Cuisine", "Heritage Restaurant"),
                    Meal("street_food", 100, "Local Snacks", "Street Vendors"),
                ]
            }
        }
        
        self.activity_categories = {
            'sightseeing': ['historical', 'architectural', 'nature', 'beach'],
            'adventure': ['trekking', 'water_sports', 'wildlife', 'cycling'],
            'cultural': ['museum', 'temple', 'festival', 'village'],
            'relaxation': ['spa', 'beach', 'yoga', 'meditation'],
            'food': ['street_food', 'fine_dining', 'cooking_class', 'food_tour'],
            'shopping': ['markets', 'malls', 'handicrafts', 'textiles']
        }
        
        self.indian_currencies = {
            'budget': {
                'accommodation_per_night': 1000,
                'food_per_day': 500,
                'activities_per_day': 500,
                'transport_per_day': 200
            },
            'mid_range': {
                'accommodation_per_night': 3000,
                'food_per_day': 1200,
                'activities_per_day': 1500,
                'transport_per_day': 500
            },
            'luxury': {
                'accommodation_per_night': 7000,
                'food_per_day': 2500,
                'activities_per_day': 3000,
                'transport_per_day': 1000
            }
        }
    
    def get_user_preferences(self):
        """Get user input for travel planning"""
        print("🇮🇳 Welcome to Indian Travel Planner 🇮🇳")
        print("=" * 50)
        
        # Get budget
        while True:
            try:
                budget = float(input("Enter your total budget in INR: ₹"))
                if budget <= 0:
                    print("Please enter a positive amount.")
                    continue
                break
            except ValueError:
                print("Please enter a valid number.")
        
        # Get number of days
        while True:
            try:
                days = int(input("Enter number of days (1-30): "))
                if days < 1 or days > 30:
                    print("Please enter between 1 and 30 days.")
                    continue
                break
            except ValueError:
                print("Please enter a valid number.")
        
        # Get city preference
        print("\nAvailable cities: Delhi, Mumbai, Goa, Jaipur")
        city = input("Enter preferred city: ").lower().strip()
        while city not in self.indian_cities:
            print(f"City not available. Please choose from: {', '.join(self.indian_cities.keys())}")
            city = input("Enter preferred city: ").lower().strip()
        
        # Get activity preferences
        print("\nActivity Categories:")
        for i, category in enumerate(self.activity_categories.keys(), 1):
            print(f"{i}. {category.title()}")
        
        preferred_categories = []
        print("\nEnter preferred activity categories (comma-separated, e.g., 1,3,5):")
        try:
            choices = input("Choices: ").split(',')
            for choice in choices:
                idx = int(choice.strip()) - 1
                if 0 <= idx < len(self.activity_categories):
                    preferred_categories.append(list(self.activity_categories.keys())[idx])
        except:
            print("Using default preferences...")
            preferred_categories = ['sightseeing', 'cultural']
        
        # Get additional preferences
        print("\nAdditional Preferences:")
        travel_style = input("Travel style (budget/mid_range/luxury): ").lower()
        if travel_style not in ['budget', 'mid_range', 'luxury']:
            travel_style = 'mid_range'
        
        group_size = int(input("Number of travelers: ") or "1")
        
        return {
            'budget': budget,
            'days': days,
            'city': city,
            'activity_categories': preferred_categories,
            'travel_style': travel_style,
            'group_size': group_size
        }
    
    def plan_itinerary(self, preferences: Dict) -> Dict:
        """Create initial itinerary plan"""
        print("\n" + "="*50)
        print("🧭 PLANNING YOUR ITINERARY...")
        print("="*50)
        
        city_data = self.indian_cities[preferences['city']]
        daily_budget = preferences['budget'] / preferences['days']
        
        # Calculate budget allocation based on travel style
        budget_guide = self.indian_currencies[preferences['travel_style']]
        
        # Adjust for group size
        group_size = preferences['group_size']
        
        itinerary = {
            'city': preferences['city'].title(),
            'days': preferences['days'],
            'total_budget': preferences['budget'],
            'group_size': group_size,
            'travel_style': preferences['travel_style'],
            'daily_plans': [],
            'cost_breakdown': {
                'accommodation': 0,
                'activities': 0,
                'meals': 0,
                'transportation': 0,
                'miscellaneous': 0
            }
        }
        
        # Select accommodation
        accommodation = self.select_accommodation(
            city_data['accommodations'], 
            budget_guide['accommodation_per_night'] * group_size,
            preferences['travel_style']
        )
        
        # Plan each day
        for day in range(1, preferences['days'] + 1):
            daily_plan = self.plan_day(
                day=day,
                city_data=city_data,
                preferred_categories=preferences['activity_categories'],
                daily_budget=daily_budget,
                budget_guide=budget_guide,
                group_size=group_size
            )
            
            # Add accommodation cost
            daily_plan['accommodation'] = accommodation
            daily_plan['total_cost'] += accommodation.cost_per_night * group_size
            
            itinerary['daily_plans'].append(daily_plan)
            
            # Update cost breakdown
            itinerary['cost_breakdown']['accommodation'] += accommodation.cost_per_night * group_size
            itinerary['cost_breakdown']['activities'] += daily_plan['activities_cost']
            itinerary['cost_breakdown']['meals'] += daily_plan['meals_cost']
            itinerary['cost_breakdown']['transportation'] += daily_plan['transport_cost']
        
        # Calculate totals
        itinerary['total_estimated_cost'] = sum(itinerary['cost_breakdown'].values())
        itinerary['budget_remaining'] = preferences['budget'] - itinerary['total_estimated_cost']
        
        return itinerary
    
    def select_accommodation(self, accommodations, budget_limit, travel_style):
        """Select accommodation based on budget and style"""
        filtered = [acc for acc in accommodations if acc.cost_per_night <= budget_limit]
        
        if not filtered:
            # If no accommodation within budget, select cheapest
            return min(accommodations, key=lambda x: x.cost_per_night)
        
        # Sort by rating and cost
        if travel_style == 'luxury':
            filtered.sort(key=lambda x: (-x.rating, x.cost_per_night))
        elif travel_style == 'budget':
            filtered.sort(key=lambda x: (x.cost_per_night, -x.rating))
        else:  # mid_range
            filtered.sort(key=lambda x: (-x.rating, x.cost_per_night))
        
        return filtered[0]
    
    def plan_day(self, day, city_data, preferred_categories, daily_budget, budget_guide, group_size):
        """Plan activities for a single day"""
        daily_plan = {
            'day': day,
            'activities': [],
            'meals': [],
            'transportation': [],
            'activities_cost': 0,
            'meals_cost': 0,
            'transport_cost': 0,
            'total_cost': 0
        }
        
        # Filter activities by preferred categories
        available_activities = []
        for activity in city_data['activities']:
            for category in preferred_categories:
                if activity.category in self.activity_categories.get(category, []):
                    available_activities.append(activity)
                    break
        
        if not available_activities:
            available_activities = city_data['activities']
        
        # Time slots for the day
        time_slots = {
            'morning': {'start': 9, 'end': 12, 'hours': 3},
            'afternoon': {'start': 13, 'end': 17, 'hours': 4},
            'evening': {'start': 18, 'end': 21, 'hours': 3}
        }
        
        # Select activities for each time slot
        selected_activities = []
        used_budget = 0
        activity_budget = budget_guide['activities_per_day'] * group_size
        
        for slot_name, slot in time_slots.items():
            slot_activities = [act for act in available_activities 
                             if act.best_time == slot_name 
                             and act.cost_per_person * group_size <= activity_budget - used_budget
                             and act.duration_hours <= slot['hours']]
            
            if slot_activities:
                # Sort by value (rating proxy - lower cost, longer duration)
                slot_activities.sort(key=lambda x: x.cost_per_person / x.duration_hours)
                selected = slot_activities[0]
                selected_activities.append(selected)
                used_budget += selected.cost_per_person * group_size
        
        daily_plan['activities'] = selected_activities
        daily_plan['activities_cost'] = used_budget
        
        # Plan meals
        meals = []
        meal_budget = budget_guide['food_per_day'] * group_size
        meal_types = ['breakfast', 'lunch', 'dinner']
        
        for meal_type in meal_types:
            available_meals = [meal for meal in city_data['meals'] if meal.type == meal_type]
            if available_meals:
                # Select based on budget
                affordable_meals = [m for m in available_meals 
                                  if m.cost_per_meal * group_size <= meal_budget / 3]
                if affordable_meals:
                    meals.append(random.choice(affordable_meals))
                else:
                    meals.append(min(available_meals, key=lambda x: x.cost_per_meal))
        
        daily_plan['meals'] = meals
        daily_plan['meals_cost'] = sum(meal.cost_per_meal * group_size for meal in meals)
        
        # Plan transportation
        transport = []
        transport_budget = budget_guide['transport_per_day'] * group_size
        
        # Use mix of transport based on activities
        if selected_activities:
            # Select appropriate transport
            affordable_transport = [t for t in city_data['transportation'] 
                                  if t.cost * group_size <= transport_budget]
            
            if affordable_transport:
                # For multiple activities, use daily pass or mix
                if len(selected_activities) > 2:
                    # Look for daily passes
                    daily_passes = [t for t in affordable_transport if 'daily' in t.description.lower() 
                                   or 'hop' in t.description.lower()]
                    if daily_passes:
                        transport.append(min(daily_passes, key=lambda x: x.cost))
                    else:
                        transport.append(random.choice(affordable_transport))
                else:
                    transport.append(random.choice(affordable_transport))
        
        daily_plan['transportation'] = transport
        daily_plan['transport_cost'] = sum(t.cost * group_size for t in transport)
        
        daily_plan['total_cost'] = daily_plan['activities_cost'] + daily_plan['meals_cost'] + daily_plan['transport_cost']
        
        return daily_plan
    
    def check_budget_constraints(self, itinerary: Dict) -> Tuple[bool, float]:
        """Check if itinerary exceeds budget"""
        total_cost = itinerary['total_estimated_cost']
        budget = itinerary['total_budget']
        
        if total_cost > budget:
            return False, total_cost - budget
        return True, budget - total_cost
    
    def replan_itinerary(self, itinerary: Dict, overspent_amount: float) -> Dict:
        """Re-plan itinerary to fit within budget"""
        print(f"\n⚠️  Budget exceeded by ₹{overspent_amount:.2f}")
        print("🔄 RE-PLANNING ITINERARY...")
        
        # Cost reduction strategies
        reduction_strategies = [
            self.reduce_accommodation_cost,
            self.reduce_activity_cost,
            self.reduce_meal_cost,
            self.reduce_transportation_cost
        ]
        
        # Apply reduction strategies until within budget
        for strategy in reduction_strategies:
            itinerary = strategy(itinerary, overspent_amount)
            within_budget, remaining = self.check_budget_constraints(itinerary)
            if within_budget:
                print(f"✓ Budget constraint satisfied! Remaining: ₹{remaining:.2f}")
                return itinerary
            overspent_amount = remaining
        
        # If still over budget, apply aggressive reductions
        print("⚠️  Applying aggressive budget reductions...")
        itinerary = self.apply_aggressive_reductions(itinerary)
        
        return itinerary
    
    def reduce_accommodation_cost(self, itinerary: Dict, amount_to_save: float) -> Dict:
        """Reduce accommodation costs"""
        city_data = self.indian_cities[itinerary['city'].lower()]
        current_acc = itinerary['daily_plans'][0]['accommodation']
        
        # Find cheaper accommodation
        cheaper_options = [
            acc for acc in city_data['accommodations']
            if acc.cost_per_night < current_acc.cost_per_night
        ]
        
        if cheaper_options:
            # Sort by cost
            cheaper_options.sort(key=lambda x: x.cost_per_night)
            new_accommodation = cheaper_options[0]
            
            # Calculate savings
            savings_per_night = (current_acc.cost_per_night - new_accommodation.cost_per_night) * itinerary['group_size']
            total_savings = savings_per_night * itinerary['days']
            
            # Update itinerary
            for day_plan in itinerary['daily_plans']:
                day_plan['accommodation'] = new_accommodation
                day_plan['total_cost'] -= savings_per_night
            
            itinerary['cost_breakdown']['accommodation'] -= total_savings
            itinerary['total_estimated_cost'] -= total_savings
            itinerary['budget_remaining'] += total_savings
            
            print(f"✓ Switched to cheaper accommodation: {new_accommodation.name} (Save ₹{total_savings:.2f})")
        
        return itinerary
    
    def reduce_activity_cost(self, itinerary: Dict, amount_to_save: float) -> Dict:
        """Reduce activity costs"""
        city_data = self.indian_cities[itinerary['city'].lower()]
        
        # Find free or cheaper activities
        free_activities = [act for act in city_data['activities'] if act.cost_per_person == 0]
        cheap_activities = [act for act in city_data['activities'] if act.cost_per_person <= 100]
        
        total_savings = 0
        
        for day_plan in itinerary['daily_plans']:
            for i, activity in enumerate(day_plan['activities']):
                if activity.cost_per_person > 0:
                    # Try to replace with free activity
                    if free_activities and activity.best_time in ['morning', 'afternoon']:
                        replacement = random.choice([act for act in free_activities 
                                                   if act.best_time == activity.best_time])
                        if replacement:
                            savings = activity.cost_per_person * itinerary['group_size']
                            day_plan['activities'][i] = replacement
                            day_plan['activities_cost'] -= savings
                            day_plan['total_cost'] -= savings
                            total_savings += savings
                            print(f"  - Replaced {activity.name} with free activity: {replacement.name}")
        
        if total_savings > 0:
            itinerary['cost_breakdown']['activities'] -= total_savings
            itinerary['total_estimated_cost'] -= total_savings
            itinerary['budget_remaining'] += total_savings
        
        return itinerary
    
    def reduce_meal_cost(self, itinerary: Dict, amount_to_save: float) -> Dict:
        """Reduce meal costs"""
        city_data = self.indian_cities[itinerary['city'].lower()]
        
        # Find cheaper meal options
        cheap_meals = []
        for meal_type in ['breakfast', 'lunch', 'dinner']:
            type_meals = [m for m in city_data['meals'] if m.type == meal_type]
            if type_meals:
                cheap_meals.append(min(type_meals, key=lambda x: x.cost_per_meal))
        
        total_savings = 0
        
        for day_plan in itinerary['daily_plans']:
            for i, meal in enumerate(day_plan['meals']):
                # Find cheaper alternative for this meal type
                cheaper_alternatives = [m for m in cheap_meals if m.type == meal.type and m.cost_per_meal < meal.cost_per_meal]
                if cheaper_alternatives:
                    replacement = cheaper_alternatives[0]
                    savings = (meal.cost_per_meal - replacement.cost_per_meal) * itinerary['group_size']
                    day_plan['meals'][i] = replacement
                    day_plan['meals_cost'] -= savings
                    day_plan['total_cost'] -= savings
                    total_savings += savings
        
        if total_savings > 0:
            itinerary['cost_breakdown']['meals'] -= total_savings
            itinerary['total_estimated_cost'] -= total_savings
            itinerary['budget_remaining'] += total_savings
        
        return itinerary
    
    def reduce_transportation_cost(self, itinerary: Dict, amount_to_save: float) -> Dict:
        """Reduce transportation costs"""
        city_data = self.indian_cities[itinerary['city'].lower()]
        
        # Find cheapest transportation
        cheapest_transport = min(city_data['transportation'], key=lambda x: x.cost)
        
        total_savings = 0
        
        for day_plan in itinerary['daily_plans']:
            if day_plan['transportation']:
                current_cost = sum(t.cost for t in day_plan['transportation']) * itinerary['group_size']
                new_cost = cheapest_transport.cost * itinerary['group_size']
                
                if new_cost < current_cost:
                    savings = current_cost - new_cost
                    day_plan['transportation'] = [cheapest_transport]
                    day_plan['transport_cost'] = new_cost
                    day_plan['total_cost'] -= savings
                    total_savings += savings
        
        if total_savings > 0:
            itinerary['cost_breakdown']['transportation'] -= total_savings
            itinerary['total_estimated_cost'] -= total_savings
            itinerary['budget_remaining'] += total_savings
        
        return itinerary
    
    def apply_aggressive_reductions(self, itinerary: Dict) -> Dict:
        """Apply aggressive cost reductions"""
        print("Applying aggressive cost reductions...")
        
        # Remove one activity from each day
        for day_plan in itinerary['daily_plans']:
            if len(day_plan['activities']) > 1:
                # Remove most expensive activity
                day_plan['activities'].sort(key=lambda x: x.cost_per_person, reverse=True)
                removed = day_plan['activities'].pop(0)
                savings = removed.cost_per_person * itinerary['group_size']
                day_plan['activities_cost'] -= savings
                day_plan['total_cost'] -= savings
                itinerary['cost_breakdown']['activities'] -= savings
                itinerary['total_estimated_cost'] -= savings
                print(f"  - Removed expensive activity: {removed.name} (Save ₹{savings:.2f})")
        
        return itinerary
    
    def generate_itinerary_report(self, itinerary: Dict):
        """Generate detailed itinerary report"""
        print("\n" + "="*60)
        print("🎉 FINAL TRAVEL ITINERARY - INDIAN CITIZEN SPECIAL 🎉")
        print("="*60)
        
        print(f"\n📍 Destination: {itinerary['city']}")
        print(f"📅 Duration: {itinerary['days']} days")
        print(f"👥 Travelers: {itinerary['group_size']} person(s)")
        print(f"💰 Total Budget: ₹{itinerary['total_budget']:.2f}")
        print(f"🎯 Travel Style: {itinerary['travel_style'].upper()}")
        print(f"📊 Estimated Cost: ₹{itinerary['total_estimated_cost']:.2f}")
        print(f"💵 Budget Remaining: ₹{itinerary['budget_remaining']:.2f}")
        
        # Accommodation details
        acc = itinerary['daily_plans'][0]['accommodation']
        print(f"\n🏨 ACCOMMODATION:")
        print(f"  • {acc.name} ({acc.type.title()})")
        print(f"  • Cost per night: ₹{acc.cost_per_night:.2f}")
        print(f"  • Location: {acc.location}")
        print(f"  • Total for {itinerary['days']} nights: ₹{acc.cost_per_night * itinerary['days'] * itinerary['group_size']:.2f}")
        
        # Daily plans
        print(f"\n📋 DAILY ITINERARY:")
        for day_plan in itinerary['daily_plans']:
            print(f"\n  Day {day_plan['day']} (Total: ₹{day_plan['total_cost']:.2f}):")
            print(f"  {'-'*40}")
            
            # Activities
            print(f"  🎯 ACTIVITIES:")
            for activity in day_plan['activities']:
                time_of_day = activity.best_time.upper()
                cost = activity.cost_per_person * itinerary['group_size']
                print(f"    • {time_of_day}: {activity.name}")
                print(f"      ↳ Cost: ₹{cost:.2f} | Duration: {activity.duration_hours} hrs")
                print(f"      ↳ Location: {activity.location}")
                print(f"      ↳ Description: {activity.description}")
            
            # Meals
            print(f"  🍽️  MEALS:")
            for meal in day_plan['meals']:
                cost = meal.cost_per_meal * itinerary['group_size']
                print(f"    • {meal.type.title()}: {meal.cuisine} at {meal.location} - ₹{cost:.2f}")
            
            # Transportation
            print(f"  🚗 TRANSPORTATION:")
            for transport in day_plan['transportation']:
                cost = transport.cost * itinerary['group_size']
                print(f"    • {transport.mode.title()}: {transport.description} - ₹{cost:.2f}")
        
        # Cost breakdown
        print(f"\n💰 COST BREAKDOWN:")
        print(f"  {'-'*40}")
        total = itinerary['total_estimated_cost']
        for category, amount in itinerary['cost_breakdown'].items():
            percentage = (amount / total) * 100 if total > 0 else 0
            print(f"  • {category.title()}: ₹{amount:.2f} ({percentage:.1f}%)")
        
        print(f"\n  {'TOTAL:':<20} ₹{total:.2f}")
        print(f"  {'BUDGET:':<20} ₹{itinerary['total_budget']:.2f}")
        print(f"  {'REMAINING:':<20} ₹{itinerary['budget_remaining']:.2f}")
        
        # Money saving tips for Indian travelers
        print(f"\n💡 MONEY SAVING TIPS FOR INDIAN TRAVELERS:")
        tips = [
            "• Book trains 3 months in advance for 40-50% savings",
            "• Use IRCTC app for train bookings and tatkal tickets",
            "• Consider overnight trains to save accommodation cost",
            "• Travel during off-season (monsoon) for better deals",
            "• Use UPI for payments to avoid forex charges",
            "• Carry student ID for discounts at monuments",
            "• Eat at local dhabas for authentic & cheap food",
            "• Use public transport/metro instead of taxis",
            "• Book flights on Tuesday/Wednesday for cheapest fares",
            "• Consider homestays over hotels for local experience"
        ]
        for tip in tips:
            print(f"  {tip}")
        
        # Emergency contacts for Indian travelers
        print(f"\n📞 IMPORTANT CONTACTS FOR INDIAN TRAVELERS:")
        contacts = [
            "• Police: 100",
            "• Ambulance: 102/108",
            "• Fire: 101",
            "• Tourist Helpline: 1363/1800-11-1363",
            "• Women Helpline: 1091",
            "• Railway Enquiry: 139",
            "• Local Tourism Office: Check state tourism website"
        ]
        for contact in contacts:
            print(f"  {contact}")
    
    def save_itinerary_to_file(self, itinerary: Dict, filename: str = "travel_itinerary.json"):
        """Save itinerary to JSON file"""
        # Convert dataclasses to dictionaries
        def convert_to_dict(obj):
            if hasattr(obj, '__dict__'):
                return obj.__dict__
            return obj
        
        import json
        
        # Create serializable copy
        itinerary_copy = {}
        for key, value in itinerary.items():
            if key == 'daily_plans':
                daily_plans_copy = []
                for day_plan in value:
                    day_plan_copy = {}
                    for k, v in day_plan.items():
                        if isinstance(v, list):
                            day_plan_copy[k] = [convert_to_dict(item) for item in v]
                        elif hasattr(v, '__dict__'):
                            day_plan_copy[k] = convert_to_dict(v)
                        else:
                            day_plan_copy[k] = v
                    daily_plans_copy.append(day_plan_copy)
                itinerary_copy[key] = daily_plans_copy
            else:
                itinerary_copy[key] = value
        
        with open(filename, 'w') as f:
            json.dump(itinerary_copy, f, indent=2, default=convert_to_dict)
        
        print(f"\n✅ Itinerary saved to {filename}")
    
    def run(self):
        """Main execution function"""
        print("="*60)
        print("🇮🇳 INDIAN TRAVEL PLANNER AGENT 🇮🇳")
        print("="*60)
        
        # Get user preferences
        preferences = self.get_user_preferences()
        
        # Initial planning
        itinerary = self.plan_itinerary(preferences)
        
        # Check budget constraints
        within_budget, amount = self.check_budget_constraints(itinerary)
        
        # Re-plan if budget exceeded
        if not within_budget:
            itinerary = self.replan_itinerary(itinerary, amount)
        
        # Generate final report
        self.generate_itinerary_report(itinerary)
        
        # Save to file
        self.save_itinerary_to_file(itinerary)
        
        print("\n" + "="*60)
        print("🎉 TRAVEL PLANNING COMPLETE! HAVE A SAFE JOURNEY! 🎉")
        print("="*60)

# Run the travel planner
if __name__ == "__main__":
    planner = IndianTravelPlanner()
    planner.run()