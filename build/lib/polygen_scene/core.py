import numpy as np
import matplotlib.pyplot as plt

# Nature Polynomials
nature_polynomials = {
    "mountain": lambda x: -0.1*x**4 + x**2,
    "hill": lambda x: -0.05*x**2 + 2,
    "valley": lambda x: 0.1*x**4 - x**2,
    "river": lambda x: 0.3*np.sin(0.5*x) + 0.1*x,
    "lake": lambda x: -0.2*x**2 + 1,
    "tree": lambda x: -0.2*x**2 + 2,
    "leaf": lambda x: np.exp(-x**2) * (1 - 0.5*x**2),
    "sun": lambda x: np.where(x**2 <= 9, np.sqrt(9 - x**2), 0),
    "moon": lambda x: np.where(x**2 <= 4, np.sqrt(4 - x**2), 0),
    "cloud": lambda x: np.exp(-x**2),
    "wave": lambda x: np.sin(x),
    "grass": lambda x: 0.2*np.sin(5*x),
    "rock": lambda x: -0.3*x**2 + 1,
    "flower": lambda x: np.sin(3*x) * np.exp(-x**2),
    "rainbow": lambda x: np.sin(x) + np.sin(2*x),
    "fog": lambda x: 0.1*np.exp(-x**2),
    "canyon": lambda x: -0.2*x**4 + x**2,
    "desert": lambda x: 0.1*x**3 - 0.5*x,
    "volcano": lambda x: -0.1*x**2 + abs(x),
    "beach": lambda x: 0.2*np.sin(2*x) + 0.1*x,
    "cliff": lambda x: -abs(x) + 2,
    "island": lambda x: -0.2*x**2 + 2,
    "pond": lambda x: -0.1*x**2 + 0.5,
    "meadow": lambda x: 0.2*np.sin(4*x),
    "glacier": lambda x: -0.05*x**2 + 1.5,
    "cave": lambda x: -np.abs(x) + 2,
    "hillock": lambda x: -0.1*x**2 + 1.2,
    "stream": lambda x: 0.2*np.sin(0.3*x),
    "plateau": lambda x: np.clip(x, -2, 2),
    "grove": lambda x: 0.1*np.sin(3*x) + 0.2,
    "savanna": lambda x: 0.05*x**2 + 0.1*np.sin(2*x),
    "bay": lambda x: -0.2*x**2 + 1.5,
    "marsh": lambda x: 0.1*np.sin(5*x) + 0.05*x,
    "rain": lambda x: -abs(x) + 1,
    "snow": lambda x: np.cos(x) * np.exp(-x**2),
    "sunset": lambda x: np.sin(x) * np.exp(-0.1*x**2),
    "forest": lambda x: 0.1*np.sin(3*x) + 0.05*x**2,
    "ridge": lambda x: -0.1*x**2 + 2*np.sin(x),
    "field": lambda x: 0.05*x**2 + 0.1*np.sin(2*x)
}

# Animal Polynomials
animal_polynomials = {
    "bird": lambda x: np.sin(x) * np.exp(-x**2),
    "cat": lambda x: -0.2*x**3 + 1.5*x**2 - 2*x + 3,
    "fish": lambda x: -0.3*x**2 + 2,
    "dog": lambda x: -0.1*x**2 + 1,
    "snake": lambda x: 0.3*np.sin(2*x),
    "rabbit": lambda x: -0.2*x**2 + 1.5,
    "elephant": lambda x: 0.1*x**3 - x,
    "butterfly": lambda x: np.sin(3*x) * np.exp(-x**2),
    "whale": lambda x: -0.3*x**2 + 1.2,
    "bee": lambda x: np.exp(-x**2),
    "owl": lambda x: np.where(x**2 <= 1, np.sqrt(1 - x**2), 0),
    "fox": lambda x: 0.1*x**3 - x + 2,
    "giraffe": lambda x: -0.05*x**2 + 3,
    "kangaroo": lambda x: -0.2*x**2 + 2.5,
    "zebra": lambda x: np.sin(4*x),
    "parrot": lambda x: -abs(x) + 1.5,
    "rhino": lambda x: 0.2*x**2,
    "swan": lambda x: -0.1*x**2 + 2,
    "wolf": lambda x: -0.2*x**2 + 1.8,
    "lizard": lambda x: 0.1*x**3 - x,
    "mouse": lambda x: np.where(x**2 <= 1, np.sqrt(1 - x**2), 0),
    "duck": lambda x: -0.1*x**2 + 1,
    "goat": lambda x: 0.2*x**2 - 1,
    "bear": lambda x: -0.3*x**2 + 1,
    "turtle": lambda x: -0.2*x**2 + 2,
    "chicken": lambda x: np.sin(3*x),
    "cow": lambda x: -abs(x) + 2,
    "pig": lambda x: -0.1*x**2 + 0.8,
    "crab": lambda x: -abs(x) + 1,
    "ant": lambda x: -0.1*x**2 + 0.5
}

# Human Polynomials
human_polynomials = {
    "head": lambda x: -0.5*x**2 + 4,
    "arm": lambda x: 0.1*x**3 - x,
    "leg": lambda x: -0.2*x**2 + 3,
    "eye": lambda x: np.where(x**2 <= 1, np.sqrt(1 - x**2), 0),
    "mouth": lambda x: np.sin(x),
    "ear": lambda x: -0.2*x**2 + 1,
    "hand": lambda x: -0.2*x**2 + 1.5,
    "foot": lambda x: -0.3*x**2 + 1.2,
    "hair": lambda x: 0.2*np.sin(5*x),
    "nose": lambda x: -abs(x) + 1,
    "finger": lambda x: -0.1*x**2 + 1,
    "toe": lambda x: -0.1*x**2 + 0.5,
    "neck": lambda x: -0.05*x**2 + 2,
    "shoulder": lambda x: -0.1*x**2 + 2.5,
    "waist": lambda x: -0.1*x**2 + 1.8
}

# Object Polynomials
object_polynomials = {
    "car": lambda x: -0.1*x**2 + 2,
    "wheel": lambda x: np.where(x**2 <= 1, np.sqrt(1 - x**2), 0),
    "house": lambda x: -abs(x) + 3,
    "door": lambda x: -0.2*x**2 + 2,
    "window": lambda x: -0.1*x**2 + 1,
    "tent": lambda x: -abs(x) + 3,
    "umbrella": lambda x: -x**2 + 4,
    "table": lambda x: -0.1*x**2 + 1.5,
    "chair": lambda x: -0.2*x**2 + 1,
    "lamp": lambda x: -0.2*x**2 + 1.2,
    "book": lambda x: -0.1*x**2 + 1,
    "pen": lambda x: -0.05*x**2 + 1.2,
    "cup": lambda x: -0.2*x**2 + 1,
    "plate": lambda x: np.where(x**2 <= 1, np.sqrt(1 - x**2), 0),
    "bed": lambda x: -0.1*x**2 + 2,
    "mirror": lambda x: -0.1*x**2 + 1.5,
    "frame": lambda x: -abs(x) + 2,
    "keyboard": lambda x: 0.1*np.sin(5*x),
    "monitor": lambda x: -0.1*x**2 + 2,
    "phone": lambda x: -0.05*x**2 + 1.5,
    "bottle": lambda x: -0.2*x**2 + 1.8,
    "box": lambda x: np.clip(x, -1, 1),
    "umbrella_top": lambda x: -x**2 + 4,
    "tent_peak": lambda x: -abs(x) + 3,
    "bench": lambda x: -0.1*x**2 + 1.5,
    "lamp_shade": lambda x: -0.2*x**2 + 1.2,
    "fan_blade": lambda x: np.sin(3*x),
    "clock_face": lambda x: np.where(x**2 <= 4, np.sqrt(4 - x**2), 0),
    "book_cover": lambda x: -0.1*x**2 + 1,
    "cup_rim": lambda x: np.where(x**2 <= 1, np.sqrt(1 - x**2), 0),
    "plate_edge": lambda x: np.where(x**2 <= 1, np.sqrt(1 - x**2), 0),
    "bed_frame": lambda x: -0.1*x**2 + 2,
    "mirror_glass": lambda x: -0.1*x**2 + 1.5
}

abstract_polynomials = {
    "spiral": lambda x: x*np.sin(x),
    "waveform": lambda x: np.sin(2*x),
    "zigzag": lambda x: np.sign(np.sin(5*x)),
    "swirl": lambda x: np.sin(x**2),
    "petal": lambda x: np.sin(3*x) * np.exp(-x**2),
    "ripple": lambda x: np.sin(x) / (1 + x**2),
    "pulse": lambda x: np.exp(-x**2) * np.sin(5*x),
    "flare": lambda x: np.abs(np.sin(x)),
    "loop": lambda x: np.sin(x) + np.sin(2*x),
    "arc": lambda x: np.where((x/2)**2 <= 1, np.sqrt(1 - (x/2)**2), 0),
    "curve": lambda x: -0.1*x**2 + 1,
    "fold": lambda x: np.abs(x),
    "bounce": lambda x: np.abs(np.sin(x)),
    "echo": lambda x: np.sin(x) * np.exp(-0.5*x**2),
    "wavelet": lambda x: np.sin(10*x) * np.exp(-x**2),
    "fringe": lambda x: np.sin(8*x),
    "glow": lambda x: np.exp(-x**2),
    "shade": lambda x: np.exp(-0.5*x**2),
    "twist": lambda x: x*np.cos(x),
    "flare_loop": lambda x: np.abs(np.sin(x)) + np.sin(2*x)
}

polynomials = {}
polynomials.update(nature_polynomials)
polynomials.update(animal_polynomials)
polynomials.update(human_polynomials)
polynomials.update(object_polynomials)
polynomials.update(abstract_polynomials)

def extract_objects(sentence):
    words = sentence.lower().split()
    return [word for word in words if word in polynomials]

def draw_scene(objects, resolution=400):
    x = np.linspace(0, 5, resolution)
    plt.figure(figsize=(14, 8))

    x_offset = 0
    y_offset = 0

    for obj in objects:
        func = polynomials[obj]
        y = func(x)
        y = np.clip(y, 0, None)
        x_shifted = x + x_offset
        color = np.random.choice(['skyblue', 'green', 'orange', 'gray', 'brown', 'purple', 'pink', 'red', 'yellow'])
        plt.fill_between(x_shifted, y + y_offset, y_offset, color=color, alpha=0.6, label=obj)
        x_offset += 6

    plt.legend()
    plt.title("Scene from Sentence (Polynomial-Based)")
    plt.xlim(0, x_offset + 5)
    plt.ylim(0, y_offset + 6)
    plt.axis("off")
    plt.show()

if __name__ == "__main__":
    sentence = input("Describe your scene (e.g. 'bee tree zebra'): ")
    objects = extract_objects(sentence)
    if objects:
        draw_scene(objects)
    else:
        print("No recognizable objects found.")

