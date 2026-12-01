"""Build ../index.html from the slide modules. Run: python3 src/build.py"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from shell import build
import slides_a, slides_b
S = slides_a.slides() + slides_b.slides()
print("slides:", len(S))
build(S, os.path.join(H, "..", "index.html"), "Procurement · Inside the AI Commons")
