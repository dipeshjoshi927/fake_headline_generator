# import random module and time module
import random
from datetime import datetime

# Al categories and their subjects, actions, places

categories = {
    "sports": {
        "subjects": [
            "A retired footballer",
            "The angry referee",
            "An overexcited mascot",
            "A tennis-playing giraffe",
            "A blindfolded archer",
            "The team’s emotional water bottle",
            "A soccer-playing llama",
            "An AI basketball coach"
        ],
        "actions": [
            "throws a shoe at the crowd",
            "breakdances after scoring",
            "starts coaching squirrels",
            "wins gold using a frying pan",
            "kicks the ball into orbit",
            "mistakes a hotdog for a baton",
            "juggles three bowling balls",
            "hosts a yoga session mid-match",
            "argues with a vending machine",
            "rides a scooter during penalty shootout"
        ],
        "places": [
            "at the world cup final!!",
            "on the Olympic field!!",
            "in a stadium full of cats!!",
            "during halftime at the Superbowl!!",
            "on a treadmill-powered track!!",
            "inside the locker room of chaos!!",
            "at a haunted gym!!",
            "during the mascot parade!!"

        ]
    },
"politics": {
    "subjects": [
        "The president’s dog",
        "A talking microphone",
        "An undercover journalist",
        "A very confused senator",
        "A campaign balloon that won't deflate",
        "The vice president’s clone",
        "A malfunctioning lie detector",
        "A teleprompter with attitude"
    ],
    "actions": [
        "signs a treaty with ducks",
        "accidentally declares war on pillows",
        "hosts a dance-off in parliament",
        "gives a speech in rhymes",
        "bans boring speeches forever",
        "challenges a goose to debate",
        "replaces all taxes with hugs",
        "delivers a speech via kazoo",
        "appoints a potato as minister",
        "starts a campaign on Mars"
    ],
    "places": [
        "in the House of Naps!!",
        "at a secret donut summit!!",
        "on top of a campaign bus!!",
        "in the underground debate bunker!!",
        "inside a glitter-filled press room!!",
        "during a rain of confetti!!",
        "at the national hiccup convention!!",
        "inside a giant novelty hat!!"
    ]
},
"economy": {
    "subjects": [
        "The CEO of Sandwiches Inc.",
        "An unemployed robot",
        "A stock-trading goat",
        "A very rich raccoon",
        "A budget-conscious alien",
        "An economist with a pogo stick",
        "A gold-hoarding squirrel",
        "The ghost of Wall Street"
    ],
    "actions": [
        "invests in cheese futures",
        "declares bankruptcy in piggy banks",
        "launches a new crypto called 'MooCoin'",
        "gives financial advice to ducks",
        "tries to sell the sky",
        "buys all the world's rubber bands",
        "opens a discount spaceship shop",
        "trades socks as currency",
        "creates an app for trading cookies",
        "starts an MLM for glitter glue"
    ],
    "places": [
        "on the Wall Street playground!!",
        "inside a cash-filled trampoline park!!",
        "at the donut exchange!!",
        "during a global pie shortage!!",
        "in a vault of marshmallows!!",
        "on the stock floor of dreams!!",
        "inside a golden bouncy castle!!",
        "at a business lunch in a bounce house!!"
    ]
},
"movies": {
    "subjects": [
        "A dramatic popcorn kernel",
        "The ghost of a film critic",
        "A talking movie ticket",
        "The director’s pet iguana",
        "A clumsy stunt double",
        "A diva camera operator",
        "An overly dramatic boom mic",
        "A CGI character gone rogue"
    ],
    "actions": [
        "wins Best Actor by accident",
        "gets cast as a superhero",
        "spoils every plot twist",
        "reviews itself on Rotten Tomatoes",
        "screams during the quiet scenes",
        "auditions for a cooking show",
        "steals the script mid-shoot",
        "breaks the fourth wall repeatedly",
        "directs a movie about itself",
        "starts a fan club for villains"
    ],
    "places": [
        "at the midnight premiere!!",
        "inside a malfunctioning IMAX!!",
        "during a silent film marathon!!",
        "in the director's basement!!",
        "on a moving train theater!!",
        "inside a popcorn avalanche!!",
        "in a haunted green screen studio!!",
        "at a film festival in space!!"
    ]
},
"actors": {
    "subjects": [
        "A method actor who won’t break character",
        "The invisible stunt double",
        "A confused soap opera star",
        "A child actor turned detective",
        "A stage actor lost on a movie set",
        "A villain stuck in a hero’s costume",
        "An actor with 3 identical twins",
        "An actor allergic to fame"
    ],
    "actions": [
        "auditions for a cooking show",
        "forgets they're not on set",
        "starts a one-man musical in public",
        "argues with their own reflection",
        "dramatically quits mid-monologue",
        "cries in 14 languages",
        "asks Siri for acting tips",
        "signs autographs in their sleep",
        "delivers pizza instead of lines",
        "screams ‘cut!’ at strangers"
    ],
    "places": [
        "on the red carpet of confusion!!",
        "during a celebrity roast gone wrong!!",
        "in a drive-thru acting class!!",
        "on a yacht made of glitter!!",
        "inside a trailer full of wigs!!",
        "in an elevator with fans!!",
        "at an awards show for cats!!",
        "in a dramatic coffee shop scene!!"
    ]
},
"singers": {
    "subjects": [
        "A tone-deaf pop star",
        "A ghost who sings jazz",
        "An opera-singing parrot",
        "A DJ with no rhythm",
        "A rapper stuck in slow motion",
        "A karaoke champion from Mars",
        "A yodeler with stage fright",
        "An autotune-obsessed grandma"
    ],
    "actions": [
        "releases a single only dogs can hear",
        "accidentally autotunes a speech",
        "starts a band with kitchen appliances",
        "performs a concert in space",
        "lip-syncs at a funeral",
        "forgets the lyrics mid-anthem",
        "remixes the national anthem with dubstep",
        "holds a mic like a baguette",
        "starts a world tour in their garage",
        "collaborates with a goat"
    ],
    "places": [
        "on top of a giant disco ball!!",
        "at a karaoke battle royale!!",
        "in a bathroom with perfect acoustics!!",
        "during a power outage rave!!",
        "at a silent concert!!",
        "in an upside-down music hall!!",
        "on the moon's only stage!!",
        "in a bass-boosted bakery!!"
    ]
    }
}

# function to save headlines
def save_headline(category,headline):
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    fileName = 'news.txt'
    
    with open(fileName, "a", encoding="utf-8") as file:
        file.write(f"[{category.upper()}] {date_str}- {headline}\n")
    
    print(f"\n Headline saved to '{fileName}'.")
    
# start the while loop
while True:
    
    #show available categories
    print("\n Available Categories:")
    for cat in categories:
        print(f"-{cat}")
    
    #Ask user to pick a category
    category = input("\n Choose a category (or type 'exit' to quit):").strip().lower()

    if category == "exit":
        break
    
    #validate the category
    if category not in categories:
        print("Invalid Category, Please try again...")
        continue
    
    #select random parts from chosen category
    subject = random.choice(categories[category]["subjects"])
    action = random.choice(categories[category]["actions"])
    place = random.choice(categories[category]["places"])
    
    #create headline
    headline = f"📰Breaking News ({category.title()}): {subject} {action} {place}"
    print("\n" + headline)

    #Save to file
    save_headline(category,headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break

print("Thank you for using this system.")