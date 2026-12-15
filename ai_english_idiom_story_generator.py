"""AI English Idiom Story Generator."""
import random
from dataclasses import dataclass
@dataclass
class Idiom:
    phrase: str; meaning: str; sentence: str
IDIOMS=[
 Idiom("break the ice","start a conversation socially","A funny joke helped break the ice in the new class."),
 Idiom("piece of cake","something very easy","The maths test was a piece of cake for Meera."),
 Idiom("hit the books","start studying seriously","With exams near, it was time to hit the books."),
 Idiom("under the weather","feeling slightly ill","He stayed home because he was under the weather."),
 Idiom("cost an arm and a leg","very expensive","That imported cycle would cost an arm and a leg."),
 Idiom("once in a blue moon","very rarely","We visit our village once in a blue moon."),
 Idiom("spill the beans","reveal a secret","She did not want to spill the beans about the party."),
 Idiom("the ball is in your court","it is your turn to act","I sent my proposal; now the ball is in your court."),
 Idiom("burn the midnight oil","work late into the night","He had to burn the midnight oil to finish the project."),
 Idiom("a blessing in disguise","hidden benefit in bad luck","Missing the bus was a blessing in disguise; he met an old friend.")]
class StoryGenerator:
    OPENINGS=["One bright morning, {name} faced a brand new challenge.",
              "It was the school festival day, and {name} felt nervous but excited.",
              "In a busy city, {name} received an unexpected letter."]
    MIDDLES=["At first things looked difficult, but {name} stayed calm.",
             "Friends gathered around, ready to help at every step.",
             "Step by step, the plan worked better than expected."]
    ENDINGS=["By evening, {name} smiled, having learned courage and patience always win.",
             "From that day, {name} never feared a new challenge again."]
    def __init__(self,seed=3): self.rng=random.Random(seed)
    def generate(self,name="Aarav",idiom_count=4):
        chosen=self.rng.sample(IDIOMS,idiom_count)
        parts=[self.rng.choice(self.OPENINGS).format(name=name)]
        for idiom in chosen:
            parts.append(idiom.sentence); parts.append(self.rng.choice(self.MIDDLES).format(name=name))
        parts.append(self.rng.choice(self.ENDINGS).format(name=name))
        return " ".join(parts),chosen
    def quiz(self,chosen):
        print("\nFill in the blank:")
        for i,idiom in enumerate(chosen,1):
            print(f"Q{i}. {idiom.sentence.replace(idiom.phrase,'______')}")
        print("\nAnswers:",", ".join(i.phrase for i in chosen))
if __name__=="__main__":
    story,chosen=StoryGenerator(seed=11).generate("Meera",4)
    print("=== AI English Idiom Story Generator ===\n"); print(story)
    print("\nIdioms used:")
    for i in chosen: print(f" - {i.phrase}: {i.meaning}")
    StoryGenerator().quiz(chosen)

# ---------------------------------------------------------------------------
# Learning notes
# ---------------------------------------------------------------------------
# This project is intentionally pure standard-library Python so it runs
# anywhere with Python 3.x and no pip installs.
#
# Ideas to extend it:
#   1. Replace the built-in demo data with your own school examples.
#   2. Add input() prompts to turn the demo into an interactive tool.
#   3. Save results to a text or JSON file for revision notes.
#   4. Add unit tests for the core calculation / logic functions.
#   5. Build a small menu that lets the user choose a mode.
#
# Concepts practised here:
#   - Classes and dataclasses for clean data modelling
#   - Functions with a single clear responsibility
#   - List/dict comprehensions and formatted string output
#   - Deterministic demo data so output is reproducible
#
#
# Study tip: read the code top to bottom once, then change one
# demo value and predict the new output before running it again.
# Predicting output is one of the fastest ways to learn Python.
#
# Common beginner mistakes to watch for:
#   - Forgetting a colon after def / class / if / for lines
#   - Mixing tabs and spaces for indentation
#   - Using a variable before assigning it a value
#   - Forgetting parentheses when calling a function
#
# If you get an error, read the last line of the traceback first:
# it names the error type, and the line number points to the cause.
# Fix one error at a time and re-run after each small change.
#
# Keep experimenting - small daily projects build real skill.
# Author: Shabd Vyas - AI Engineer (https://shabdvyas.in)
# ---------------------------------------------------------------------------
