"""
Task 4: Tech Conference Registration
The Jos Tech Conference registered participants under ticket categories:

participants = {"VIP": "Alice", "Regular": "Bob", "Student": "Charlie"}

During the first day:
- A "Guest" participant named "Daisy" joined.
- The "Student" participant canceled their registration.
- The organizers created a record for the day before removing the most recently added participant from the live system.
"""

# print(participants_snapshot)
# print(participants)

participants = {"VIP": "Alice", "Regular": "Bob", "Student": "Charlie"}
print(participants)

#A "Guest" participant named "Daisy" joined.
participants.update({"Guest": "Daisy"})
print(participants)

# The "Student" participant canceled their registration.
participants.pop("Student")
print(participants)

cancelled_participant = {}
cancelled_participant.update({"Student": "Charlie"})

#  record for the day
participants_snapshot = {
	"All Participants" : participants,
	"Cancelled Participant" : cancelled_participant
}

print(f"All the participants that attended today's conference; {participants_snapshot}")

# removing the most recently added participant from the live system.

participants.pop("Guest")
print(participants)

