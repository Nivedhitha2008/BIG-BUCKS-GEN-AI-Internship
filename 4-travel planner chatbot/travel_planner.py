travel_data = {
    "ooty": {
        "info": "Ooty is a beautiful hill station in Tamil Nadu, known for its tea gardens and cool climate.",
        "places": ["Ooty Lake", "Botanical Garden", "Doddabetta Peak", "Rose Garden"],
        "activities": ["Boating", "Toy train ride", "Nature photography", "Tea garden visit"],
        "packing": ["Warm clothes", "Comfortable shoes", "Umbrella", "Water bottle"],
        "itinerary": ["Day 1: Visit Ooty Lake, Botanical Garden and Rose Garden.",
                      "Day 2: Visit Doddabetta Peak and enjoy a toy train ride."],
    },
    "kodaikanal": {
        "info": "Kodaikanal is a hill station famous for its lake, valleys and scenic viewpoints.",
        "places": ["Kodaikanal Lake", "Coaker's Walk", "Pillar Rocks", "Bryant Park"],
        "activities": ["Boating", "Cycling", "Walking", "Sightseeing"],
        "packing": ["Jacket", "Comfortable shoes", "Raincoat", "Snacks"],
        "itinerary": ["Day 1: Visit Kodaikanal Lake, Bryant Park and Coaker's Walk.",
                      "Day 2: Explore Pillar Rocks and nearby viewpoints."],
    },
    "chennai": {
        "info": "Chennai is a coastal city known for its beaches, temples and cultural attractions.",
        "places": ["Marina Beach", "Kapaleeshwarar Temple", "Fort St. George", "Guindy National Park"],
        "activities": ["Beach walk", "Trying local food", "Shopping", "Museum visit"],
        "packing": ["Cotton clothes", "Sunscreen", "Sunglasses", "Water bottle"],
        "itinerary": ["Day 1: Visit Marina Beach, Fort St. George and nearby attractions.",
                      "Day 2: Visit Kapaleeshwarar Temple and Guindy National Park."],
    },
}

print("SMART TRAVEL PLANNER")
print("Available destinations: Ooty, Kodaikanal, Chennai")
print("Type 'exit' to end the conversation.")

sections = [("Tourist Attractions", "places"), ("Recommended Activities", "activities"),
            ("Things to Pack", "packing"), ("Two-Day Travel Itinerary", "itinerary")]

while True:
    destination = input("\nWhere would you like to travel? ").lower().strip()
    if destination == "exit":
        print("Thank you for using Smart Travel Planner. Have a safe journey!")
        break
    if destination in travel_data:
        trip = travel_data[destination]
        print("\nDestination Information:")
        print(trip["info"])
        for title, key in sections:
            print(f"\n{title}:")
            for entry in trip[key]:
                print("-", entry)
    else:
        print("Sorry, destination not found.")
        print("Please try Ooty, Kodaikanal, or Chennai.")
