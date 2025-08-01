"""
Task 2: Airport Luggage Tracker
At Jos Airport, the luggage department tracked passengers and their luggage weights:

luggage = [("Alice", 23),( "Bob", 18), ("Charlie", 25)]

- you need to map each user to its corresponding luggage weight value.

Before the flight took off:
- A late passenger "Daisy" checked in with 20kg of luggage.
- Bob’s luggage went missing.
- The staff prepared a daily report before resetting for the next flight.
"""
luggage = [("Alice", 23),( "Bob", 18), ("Charlie", 25)]
luggages = dict(luggage)
print(luggages)

luggages.update({"Daisy": 20})
print(luggages)

del luggages["Bob"]
print(luggages)

missing_luggage = {}
missing_luggage.update({"Bob" : 18})

daily_report = {
	"All_luggages" : luggages,
	"Missing_luggages" : missing_luggage
 }

print(daily_report)


# Use loops to find the difference next time
#luggages.clear()
#print(luggage
