# Lesson 2: sorting the daily inbox (lists, dictionaries, loops, if)
#
# Goal: take the day's incoming faxes and emails and sort each one
# into a pile: prior authorization, billing, scheduling, records, or
# "needs a human".
#
# ALL DATA BELOW IS MADE UP. Never put real patient information
# (names, birth dates, MRNs, diagnoses) in this practice repo.
#
# Run it with:
#     python3 lesson02_inbox_sorter.py


# ---------------------------------------------------------------
# 1. A dictionary holds labelled pieces of information about ONE thing.
#    It works like a form: each field has a label (key) and an answer (value).
# ---------------------------------------------------------------
one_message = {
    "source": "fax",
    "sender": "Blue Shield",
    "text": "Prior authorization request approved for MRI lumbar spine",
}

print("Sender of the first message:", one_message["sender"])


# ---------------------------------------------------------------
# 2. A list holds MANY things in order. Square brackets [ ].
#    Here it is a list of dictionaries: the day's inbox.
# ---------------------------------------------------------------
inbox = [
    one_message,
    {"source": "email", "sender": "Patient A",
     "text": "Can I reschedule my appointment to next Tuesday?"},
    {"source": "fax", "sender": "Aetna",
     "text": "Claim denied - missing modifier, please resubmit"},
    {"source": "fax", "sender": "Dr. Lee (referring)",
     "text": "Attached are medical records and referral for consult"},
    {"source": "email", "sender": "Pharmacy",
     "text": "PA required for Ozempic, please submit form"},
    {"source": "email", "sender": "Unknown",
     "text": "Hello, following up on our conversation"},
]

print("Messages in today's inbox:", len(inbox))


# ---------------------------------------------------------------
# 3. Keywords for each pile, stored in another dictionary.
#    The key is the pile's name, the value is a list of words to look for.
# ---------------------------------------------------------------
keywords = {
    "Prior auth": ["prior authorization", "pa required", "authorization"],
    "Billing":    ["claim", "denied", "invoice", "payment", "eob"],
    "Scheduling": ["appointment", "reschedule", "cancel"],
    "Records":    ["medical records", "referral", "lab results"],
}


# ---------------------------------------------------------------
# 4. A function is a named, reusable recipe.
#    It takes something in (a message) and gives something back (a pile).
# ---------------------------------------------------------------
def choose_pile(message):
    text = message["text"].lower()          # lower-case so "Claim" matches "claim"
    for pile, words in keywords.items():    # go through each pile...
        for word in words:                  # ...and each of its keywords
            if word in text:                # is the keyword inside the message?
                return pile                 # yes: stop and answer with this pile
    return "Needs a human"                  # nothing matched


# ---------------------------------------------------------------
# 5. A loop repeats the same steps for every item in the list.
# ---------------------------------------------------------------
print()
print("TODAY'S INBOX, SORTED")
print("-" * 60)
for message in inbox:
    pile = choose_pile(message)
    print(f"[{pile:<13}] {message['source']:<5} from {message['sender']}")


# ---------------------------------------------------------------
# YOUR TURN
# a) Add a new fake message to the inbox about a "lab results" fax.
#    Run the file and check it lands in Records.
# b) Add a new pile called "Refills" with keywords like "refill"
#    and "prescription". Add a message that should land there.
# c) Puzzle: the Ozempic message says "PA required". Why does it
#    still get sorted correctly even though it is written in capitals?
# ---------------------------------------------------------------
