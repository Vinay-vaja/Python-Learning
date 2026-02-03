import random

# List of Indian subjects (people / groups)
subjects = [
    "Shah Rukh Khan",
    "Virat Kohli",
    "MS Dhoni",
    "Nirmala Sitharaman",
    "Narendra Modi",
    "A Mumbai man",
    "A Delhi uncle",
    "An IIT student",
    "A Bengaluru startup founder",
    "A Bollywood director",
    "A street food vendor",
    "An Indian mom",
    "A cricket fan",
    "An auto-rickshaw driver",
    "A UPSC aspirant",
    "A YouTuber from India",
    "A chaiwala",
    "A hostel roommate",
    "An Indian hacker",
    "A local politician"
]

# List of actions
actions = [
    "launches",
    "cancels",
    "accidentally invents",
    "dances with",
    "argues with",
    "eats",
    "declares war on",
    "forgets about",
    "celebrates",
    "criticizes",
    "buys",
    "sells",
    "leaks",
    "breaks",
    "wins against",
    "loses to",
    "runs away from",
    "gets stuck with",
    "posts about",
    "laughs at"
]

# List of Indian places or things
places_or_things = [
    "at Red Fort",
    "in Mumbai local train",
    "inside Parliament",
    "at Ganga ghat",
    "at India Gate",
    "during IPL match",
    "in a college canteen",
    "at a roadside chai stall",
    "on Twitter at 3 AM",
    "inside a Zoom meeting",
    "at a wedding function",
    "during board exams",
    "in an auto-rickshaw",
    "at a street food festival",
    "inside a coaching class",
    "on Republic Day",
    "during monsoon rains",
    "at midnight",
    "inside a WhatsApp group",
    "on live TV"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f"Namaskar! Breaking news : {subject} {action} {places_or_thing} \n"

    print(headline)

    user_input = input("You want another headline:(yes or no) ").strip().lower()

    if(user_input=="no"):
        break


print("Good by!")