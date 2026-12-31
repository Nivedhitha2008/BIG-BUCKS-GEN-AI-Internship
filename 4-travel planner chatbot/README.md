# Smart Travel Planner Chatbot

## Problem Statement
A travel company wants a chatbot that helps customers plan trips with information on places to visit, activities, items to pack and a simple itinerary.

## Features
- Welcomes the user and asks for a destination
- Shows information, attractions and activities
- Recommends items to pack
- Displays a two-day itinerary
- Continues until the user types `exit`

## Supported Destinations
Ooty, Kodaikanal and Chennai

## Technologies Used
- Python 3
- Dictionaries, lists, loops, conditional statements and string handling

## How to Run
```bash
python travel_planner.py
```

## Algorithm
1. Display a welcome message.
2. Store travel information in a dictionary.
3. Ask for a destination and convert it to lowercase.
4. If it is available, display its details and itinerary.
5. Otherwise, show a helpful message.
6. Repeat until the user enters `exit`.

## Sample Output
```text
SMART TRAVEL PLANNER
Available destinations: Ooty, Kodaikanal, Chennai
Type 'exit' to end the conversation.

Where would you like to travel? ooty

Destination Information:
Ooty is a beautiful hill station in Tamil Nadu, known for its tea gardens and cool climate.

Tourist Attractions:
- Ooty Lake
- Botanical Garden
- Doddabetta Peak
- Rose Garden

Recommended Activities:
- Boating
- Toy train ride
- Nature photography
- Tea garden visit

Things to Pack:
- Warm clothes
- Comfortable shoes
- Umbrella
- Water bottle

Two-Day Travel Itinerary:
- Day 1: Visit Ooty Lake, Botanical Garden and Rose Garden.
- Day 2: Visit Doddabetta Peak and enjoy a toy train ride.

Where would you like to travel? exit
Thank you for using Smart Travel Planner. Have a safe journey!
```

## Result
The chatbot gives users a basic two-day trip plan for the chosen destination.

## Future Improvements
- Best time to travel for each destination
- More destinations
- Understanding questions typed in natural language