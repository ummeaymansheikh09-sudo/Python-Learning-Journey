import random

score = 0
data = [
    {
        "name": "Cristiano Ronaldo",
        "follower_count": 650,
        "description": "A footballer",
        "country": "from Portugal"
    },
    {
        "name": "Lionel Messi",
        "follower_count": 505,
        "description": "A footballer",
        "country": "from Argentina"
    },
    {
        "name": "Selena Gomez",
        "follower_count": 418,
        "description": "A singer and actress",
        "country": "from USA"
    },
    {
        "name": "Ariana Grande",
        "follower_count": 375,
        "description": "A singer",
        "country": "from USA"
    },
    {
        "name": "Beyoncé",
        "follower_count": 313,
        "description": "A singer",
        "country": "from USA"
    },
    {
        "name": "Justin Bieber",
        "follower_count": 294,
        "description": "A singer",
        "country": "from Canada"
    },
    {
        "name": "Taylor Swift",
        "follower_count": 283,
        "description": "A singer",
        "country": "from USA"
    },
    {
        "name": "Virat Kohli",
        "follower_count": 274,
        "description": "A cricketer",
        "country": "from India"
    },
    {
        "name": "Neymar Jr.",
        "follower_count": 230,
        "description": "A footballer",
        "country": "from Brazil"
    },
    {
        "name": "Elon Musk",
        "follower_count": 230,
        "description": "An entrepreneur",
        "country": "from USA"
    },
    {
        "name": "Katy Perry",
        "follower_count": 205,
        "description": "A singer",
        "country": "from USA"
    },
    {
        "name": "Zendaya",
        "follower_count": 184,
        "description": "An actress",
        "country": "from USA"
    },
    {
        "name": "Kylian Mbappé",
        "follower_count": 125,
        "description": "A footballer",
        "country": "from France"
    },
    {
        "name": "Narendra Modi",
        "follower_count": 105,
        "description": "A politician",
        "country": "from India"
    },
    {
        "name": "NASA",
        "follower_count": 99,
        "description": "A space agency",
        "country": "from USA"
    },
    {
        "name": "Priyanka Chopra",
        "follower_count": 93,
        "description": "An actress",
        "country": "from India"
    },
    {
        "name": "Alia Bhatt",
        "follower_count": 87,
        "description": "An actress",
        "country": "from India"
    },
    {
        "name": "Deepika Padukone",
        "follower_count": 81,
        "description": "An actress",
        "country": "from India"
    },
    {
        "name": "MrBeast",
        "follower_count": 75,
        "description": "A YouTuber",
        "country": "from USA"
    },
    {
        "name": "Emma Watson",
        "follower_count": 74,
        "description": "An actress",
        "country": "from United Kingdom"
    },
    {
        "name": "Will Smith",
        "follower_count": 70,
        "description": "An actor",
        "country": "from USA"
    },
    {
        "name": "Akshay Kumar",
        "follower_count": 68,
        "description": "An actor",
        "country": "from India"
    },
    {
        "name": "Tom Holland",
        "follower_count": 66,
        "description": "An actor",
        "country": "from United Kingdom"
    },
    {
        "name": "Mohamed Salah",
        "follower_count": 66,
        "description": "A footballer",
        "country": "from Egypt"
    },
    {
        "name": "Leonardo DiCaprio",
        "follower_count": 61,
        "description": "An actor",
        "country": "from USA"
    },
    {
        "name": "Chris Hemsworth",
        "follower_count": 59,
        "description": "An actor",
        "country": "from Australia"
    },
    {
        "name": "Robert Downey Jr.",
        "follower_count": 58,
        "description": "An actor",
        "country": "from USA"
    },
    {
        "name": "Sachin Tendulkar",
        "follower_count": 52,
        "description": "A cricketer",
        "country": "from India"
    },
    {
        "name": "MS Dhoni",
        "follower_count": 49,
        "description": "A cricketer",
        "country": "from India"
    },
    {
        "name": "Shah Rukh Khan",
        "follower_count": 48,
        "description": "An actor",
        "country": "from India"
    }
]

def max_followers(person1_follower,person2_follower):
     if person1_follower > person2_follower:
          return 1
     else:
          return 2

def higher_lower(random_person1_details,random_person2_details):
     while True:
        compare1 = list()
        for keys in random_person1_details:
         compare1.append(random_person1_details[keys])
        print(f"Compare 1: {compare1[0]} , {compare1[2]} , {compare1[3]} ")

        print("\n\n                     VS                 \n\n")

        compare2 = list()
        for keys in random_person2_details:
         compare2.append(random_person2_details[keys])
        print(f"Compare 2 : {compare2[0]} , {compare2[2]} , {compare2[3]} ")

        user_input = int(input("Who Has More Followers ? (1/2): "))

        max_follower = max_followers( person1_follower = compare1[1] , person2_follower = compare2[1] )
        if user_input == max_follower:
         global score
         score += 1
         compare1.clear()
         compare2.clear()
         random_person3_details = random.choice(data)
         higher_lower(random_person1_details=random_person2_details,random_person2_details=random_person3_details)
         return
        else:
         print(f"You are wrong....your final score is {score}.")
         break
    

random_person1_details = random.choice(data)
random_person2_details = random.choice(data)
higher_lower(random_person1_details=random_person1_details,random_person2_details=random_person2_details)