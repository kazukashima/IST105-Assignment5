from django.shortcuts import render
from .forms import PuzzleForm
import math, random

def index(request):
    result = None
    steps = []

    if request.method == "POST":
        form = PuzzleForm(request.POST)
        if form.is_valid():
            number = form.cleaned_data["number"]
            text = form.cleaned_data["text"]

            # --- Number Puzzle ---
            if number % 2 == 0:
                parity = "even"
                number_result = math.sqrt(number)
            else:
                parity = "odd"
                number_result = number ** 3

            # --- Text Puzzle ---
            binary = " ".join(format(ord(ch), "08b") for ch in text)
            vowels = sum(1 for c in text.lower() if c in "aeiou")

            # --- Treasure Hunt ---
            target = random.randint(1, 100)
            for i in range(1, 8):
                guess = random.randint(1, 100)
                steps.append(f"Try {i}: guessed {guess}")
                if guess == target:
                    break
            win = i <= 5

         
            result = {
                "number": number,
                "parity": parity,
                "number_result": number_result,
                "binary": binary,
                "vowels": vowels,
                "steps": steps,
                "win": win,
            }
    else:
        form = PuzzleForm()

    return render(request, "puzzle/index.html", {"form": form, "result": result})
