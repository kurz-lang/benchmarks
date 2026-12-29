"""Draws nine programs at random: three normal ones, three low-level ones and three games. The ideas were written down first,
and the seed is the date of the draw."""
import random
NORMAL = """parking garage: a log of cars, prices by the hour, a bill for each customer
search engine: an index of texts, and answers in order of how well they fit
chess tournament: pairs for each round by the Swiss system
anagrams: groups of words with the same letters
rain on hills: where water stays on a map of heights
calendar: merging meetings and finding free time for a group
expression simplifier: a tree of plus, times and names
airline seats: groups that want to sit together
election: votes with an order of choices, counted in rounds
text wrapping: paragraphs in columns with even edges""".split("\n")
LOW = """memory allocator: a free list inside one block of bytes
SHA-256 of a large block of bytes
hash table with open addressing in one block of memory
LZ77 packing and unpacking of bytes
edges in a picture of bytes (Sobel)
messages in a ring of bytes, each with a CRC-32
radix sort of 32-bit numbers
search tree whose nodes are placed by hand
drawing letters of a bitmap font into a picture
computer with 16-bit registers, imitated
matrix multiplication with 32-bit decimals
UTF-8 checker and decoder""".split("\n")
GAMES = """breakout that plays itself
raycaster: the walls of a maze in 3D, drawn into memory
flock of birds that keep together
falling blocks, played by a simple robot
platform game: a hero with gravity on a map of tiles
tower defence: waves of enemies on a path
dungeon: rooms, corridors and monsters that find their way
space invaders with many bullets
snake, played by a simple robot
sprites with transparency, drawn into a picture""".split("\n")
dice = random.Random(20261229)
for name, ideas in (("normal", NORMAL), ("low level", LOW), ("games", GAMES)):
    for number in sorted(dice.sample(range(len(ideas)), 3)): print(f"{name}: {ideas[number]}")
