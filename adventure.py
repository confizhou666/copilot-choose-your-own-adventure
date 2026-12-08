import argparse
import sys

SCENES = {
    "start": {
        "text": ("You awaken at the entrance of Whispering Woods. "
                 "A mossy path splits before you: left toward a glowing stream, "
                 "right into a dark grove of twisted trees."),
        "choices": [
            ("Follow the glowing stream", "stream"),
            ("Enter the dark grove", "grove"),
        ],
    },
    "stream": {
        "text": ("The stream glitters with silver fish. A rickety bridge crosses it, "
                 "and downstream you spot a small boat tied to a stump."),
        "choices": [
            ("Cross the rickety bridge", "bridge"),
            ("Take the small boat downstream", "boat"),
        ],
    },
    "grove": {
        "text": ("The grove is silent except for a faint humming. "
                 "A stone circle stands ahead, and a narrow tunnel burrows beneath an old oak."),
        "choices": [
            ("Step into the stone circle", "circle"),
            ("Crawl into the tunnel", "tunnel"),
        ],
    },
    "bridge": {
        "text": ("Halfway across, a plank snaps! You leap and land on the far bank, "
                 "where a friendly fox waits beside a lantern-lit cottage."),
        "choices": [
            ("Follow the fox to the cottage", "ending_cottage"),
            ("Rest by the stream and watch the sunset", "ending_sunset"),
        ],
    },
    "boat": {
        "text": ("The boat drifts into a misty lake. An island with a tall tower rises ahead, "
                 "while the current pulls toward a waterfall."),
        "choices": [
            ("Row toward the tower island", "ending_tower"),
            ("Let the current carry you onward", "ending_waterfall"),
        ],
    },
    "circle": {
        "text": ("Inside the stone circle, fireflies swirl into a glowing map "
                 "showing a hidden path home, but the light is fading fast."),
        "choices": [
            ("Memorize the map and run", "ending_home"),
            ("Stay and study the stones", "ending_stones"),
        ],
    },
    "tunnel": {
        "text": ("The tunnel opens into a crystal cavern. A rope ladder leads up to daylight, "
                 "and a glittering underground river flows deeper."),
        "choices": [
            ("Climb the rope ladder", "ending_home"),
            ("Follow the underground river", "ending_cavern"),
        ],
    },
    "ending_cottage": {"text": "The fox leads you to a warm cottage. The keeper shares soup and stories, and you sleep safely. THE END - Cottage Ending.", "choices": []},
    "ending_sunset": {"text": "You watch a golden sunset as silver fish leap. At dawn, a path home appears. THE END - Sunset Ending.", "choices": []},
    "ending_tower": {"text": "In the tower you find a telescope and a journal of past travelers. You become its new keeper. THE END - Tower Ending.", "choices": []},
    "ending_waterfall": {"text": "You plunge over the waterfall into a soft pool below, laughing, and swim to a sunny meadow. THE END - Waterfall Ending.", "choices": []},
    "ending_home": {"text": "You follow the hidden path and emerge at the edge of your village as bells ring. THE END - Home Ending.", "choices": []},
    "ending_stones": {"text": "The stones whisper old songs. You wake at dawn with a pocketful of firefly light. THE END - Stones Ending.", "choices": []},
    "ending_cavern": {"text": "The river carries you to a crystal grotto where you discover a treasure of glowing gems. THE END - Cavern Ending.", "choices": []},
}

def get_choice(scene, demo_choices=None, demo_index=0):
    if demo_choices is not None:
        choice = demo_choices[demo_index % len(demo_choices)]
        print(f"> {choice}")
        return choice
    while True:
        raw = input("Enter 1 or 2: ").strip()
        if raw in ("1", "2"):
            return int(raw)
        print("Please enter 1 or 2.")

def play(demo=False):
    current = "start"
    demo_choices = [1, 1, 1]
    demo_index = 0
    print("=== Whispering Woods: A Choose-Your-Own-Adventure ===\n")
    while True:
        scene = SCENES[current]
        print(scene["text"])
        if not scene["choices"]:
            break
        for i, (label, _) in enumerate(scene["choices"], start=1):
            print(f"  {i}. {label}")
        if demo:
            choice = get_choice(scene, demo_choices, demo_index)
            demo_index += 1
        else:
            choice = get_choice(scene)
        current = scene["choices"][choice - 1][1]
        print()

def main():
    parser = argparse.ArgumentParser(description="Whispering Woods choose-your-own-adventure game")
    parser.add_argument("--demo", action="store_true", help="Play a fixed path non-interactively")
    args = parser.parse_args()
    try:
        play(demo=args.demo)
    except (KeyboardInterrupt, EOFError):
        print("\nThanks for playing!")
        sys.exit(0)

if __name__ == "__main__":
    main()
