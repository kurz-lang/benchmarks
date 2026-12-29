# Benchmarks

How Kurz compares with other languages in tokens, speed and memory. Every program runs, and gives the same answers in each language. Everything was measured between 24 and 29 December 2026.

The programs are in [nine](nine/README.md), [fresh_ten](fresh_ten/README.md), [fair_ten](fair_ten/README.md), [fair_ten_new](fair_ten_new/README.md), [sealed_ten](sealed_ten/README.md) and [strange_ten](strange_ten/README.md), which also say how to run them again. The other folders have programs from earlier studies, whose results are no longer shown. The newest test comes first; the [older ones](#older-tests) are at the end.

## Nine programs drawn by chance: normal, low level and games

**The newest test,** of 29 December 2026. Chance chose the nine programs from three lists of ideas that were written down first ([draw.py](nine/draw.py)): three normal ones, three low-level ones and three games. One AI (Claude, which also develops Kurz) wrote all versions with the same steps. The five low-level or drawing programs were written in Kurz twice: as normal Kurz, and with pointers and own memory in `unsafe:`.

**These are not the first results.** In the first run, Kurz had not been changed for these programs. After it, Kurz got faster loops, sorting, searching and choices between two fields, partly by looking at where these very programs were slow, while the other languages stayed the same. So the first run was the fairer test, and both are here. The middle times move by several percent from run to run on this computer, as Rust and Go show; the fastest times are steadier:

| Average time, C = 1 | First run, middle | Now, middle | First run, fastest | Now, fastest |
|---|---:|---:|---:|---:|
| Kurz, `unsafe:` where there is such a version | 1.14 | 1.10 | 1.13 | 0.99 |
| Rust | 1.08 | 1.15 | 1.09 | 1.06 |
| Kurz, only normal | 1.45 | 1.20 | 1.45 | 1.16 |
| Go | 1.54 | 1.50 | 1.56 | 1.53 |

On 28 older programs of this repository that also have a Rust version, normal Kurz takes 0.79 times as long as Rust. That was 0.80 before these changes, so other programs gained only about 1%.

| Average now | Time, C = 1 | Memory, C = 1 | Tokens, all nine | To build | Size of a program |
|---|---:|---:|---:|---:|---:|
| C | 1.00 | 1.00 | 7293 | 0.7 s | 15 KB |
| Kurz, `unsafe:` where there is such a version | 1.10 | 1.31 | 4625 | 1.4 s | 26 KB |
| Rust | 1.15 | 1.19 | 6335 | 1.5 s | 870 KB |
| Kurz, only normal | 1.20 | 1.70 | 4098 | 1.6 s | 29 KB |
| Go | 1.50 | 1.71 | 5389 | 0.9 s | 1646 KB |
| JavaScript | 4.05 | 8.89 | 5195 | – | – |
| Python | 50.5 | 3.58 | 4422 | – | – |

- **Normal programs:** Kurz takes 0.91 times as long as C; Rust takes 1.18 times.
- **Low-level programs:** normal Kurz takes 1.54 times as long as C, with `unsafe:` 1.22 times; Rust takes 1.19 times.
- **Games:** normal Kurz takes 1.25 times as long as C, with `unsafe:` in two of the three 1.19 times; Rust takes 1.10 times.
- **Tokens:** normal Kurz is 7% shorter than Python, 35% shorter than Rust and 44% shorter than C. With `unsafe:`, the five programs grow by 21% and are 19% shorter than in C.

**Weak spots of Kurz here:** pictures and lists of small numbers. A number in a normal list takes 4 bytes, or 8 if the list holds a number of more than 32 bits, where C can use 1 byte; and many positions and calculations are checked. So packing takes 1.5 times as long as C and 4.6 times the memory, and matrix 2 times as long. In matrix that is the size of the decimals: when the C version also uses 64-bit ones, Kurz needs 83 ms and C 98. Kurz also needed the most corrections: six of its fourteen versions did not compile at first (a number used as true or false, a name used twice, a long function inside brackets), while all other versions were right the first time.

Time in milliseconds, with the start of the program:

| Program | C | Rust | Go | JavaScript | Python | Kurz | Kurz with `unsafe:` |
|---|---:|---:|---:|---:|---:|---:|---:|
| tournament | 50 | 51 | 63 | 213 | 333 | 35 | – |
| anagrams | 62 | 150 | 110 | 302 | 1,115 | 105 | – |
| calendar | 133 | 88 | 181 | 646 | 2,716 | 85 | – |
| packing | 106 | 154 | 149 | 310 | 10,379 | 162 | 139 |
| tree | 544 | 599 | 750 | 1,760 | 6,139 | 648 | 787 |
| matrix | 58 | 60 | 131 | 597 | 19,938 | 115 | 55 |
| breakout | 80 | 79 | 88 | 263 | 9,519 | 117 | – |
| raycaster | 89 | 117 | 198 | 254 | 8,075 | 98 | 111 |
| sprites | 87 | 88 | 104 | 275 | 18,463 | 106 | 81 |

Most memory in MB:

| Program | C | Rust | Go | JavaScript | Python | Kurz | Kurz with `unsafe:` |
|---|---:|---:|---:|---:|---:|---:|---:|
| tournament | 4.7 | 7.3 | 10.5 | 47.4 | 14.3 | 8.1 | – |
| anagrams | 11.4 | 13.6 | 16.7 | 64.9 | 17.8 | 17.8 | – |
| calendar | 8.9 | 17.4 | 33.3 | 188.6 | 85.4 | 24.5 | – |
| packing | 9.0 | 9.6 | 18.7 | 60.6 | 22.5 | 41.4 | 9.5 |
| tree | 10.1 | 8.7 | 14.7 | 74.4 | 36.5 | 13.2 | 10.6 |
| matrix | 6.5 | 7.1 | 8.6 | 44.3 | 39.1 | 11.6 | 6.9 |
| breakout | 4.4 | 5.0 | 6.0 | 42.7 | 11.8 | 5.1 | – |
| raycaster | 4.7 | 5.0 | 6.4 | 43.0 | 15.5 | 5.3 | 4.9 |
| sprites | 4.6 | 5.0 | 6.4 | 43.3 | 20.1 | 5.3 | 4.9 |

Tokens without comments (o200k):

| Program | C | Rust | Go | JavaScript | Python | Kurz | Kurz with `unsafe:` |
|---|---:|---:|---:|---:|---:|---:|---:|
| tournament | 943 | 670 | 560 | 558 | 464 | 397 | – |
| anagrams | 954 | 396 | 345 | 290 | 191 | 171 | – |
| calendar | 886 | 613 | 635 | 599 | 493 | 448 | – |
| packing | 976 | 872 | 793 | 815 | 601 | 602 | 739 |
| tree | 418 | 523 | 366 | 291 | 282 | 251 | 322 |
| matrix | 348 | 267 | 277 | 253 | 155 | 179 | 283 |
| breakout | 735 | 856 | 642 | 621 | 650 | 548 | – |
| raycaster | 1176 | 1313 | 1086 | 1084 | 991 | 936 | 1025 |
| sprites | 857 | 825 | 685 | 684 | 595 | 566 | 692 |

**What to know about the numbers:** the time is the middle of nine runs (three for Python), one at a time in random order, on an Intel i5-7200U with Windows 11, plugged in. C was built with `gcc -O2`, Rust with `opt-level=2`. C sorts with its own `qsort`, which is slower than sorting in Rust; that is why Rust beats C in calendar. Python has no added packages: with NumPy, matrix would be many times faster. In matrix, C, Rust, Go, JavaScript and `unsafe:` use 32-bit decimals, but Python and normal Kurz have only 64-bit ones. The games play and draw into memory, without a window, so this does not measure a graphics card. Differences below about 10% mean little. The writer knows Kurz well, so the tokens say less than in the tests with new AI agents below.

Run it again with `python benchmark/nine/compare.py`.

## Ten strange tasks

Nine new AI agents wrote ten programs on strange subjects, such as bell ringing, knitting patterns, dice that beat each other in a ring, and the pedigree of a herd. Three wrote them in Kurz, three in Python and three in Rust. The tasks were made by another agent and stayed sealed until this version of Kurz was finished, so Kurz could not be prepared for them.

|  | Kurz 1 | Kurz 2 | Kurz 3 | Python 1 | Python 2 | Python 3 | Rust 1 | Rust 2 | Rust 3 |
|---|---|---|---|---|---|---|---|---|---|
| Tokens of the ten programs | 8124 | 8042 | 7899 | 9186 | 9120 | 9132 | 14,864 | 15,165 | 14,618 |
| Right on the first check | 8 of 10 | 9 of 10 | 10 of 10 | 10 of 10 | 10 of 10 | 10 of 10 | 10 of 10 | 10 of 10 | 10 of 10 |
| Everything the agent wrote, in tokens | 21,521 | 20,938 | 22,032 | 17,991 | 18,858 | 17,860 | 28,269 | 33,358 | 32,656 |
| Time of the ten programs | 0.81 s | 0.65 s | 0.65 s | 7.07 s | 5.89 s | 5.92 s | 0.42 s | 0.49 s | 0.48 s |
| Memory, the middle one | 7 MB | 7 MB | 7 MB | 16 MB | 18 MB | 20 MB | 6 MB | 6 MB | 6 MB |

**The Kurz programs are 12% shorter than the Python ones** and 46% shorter than the Rust ones. That is less than the 21% of the test before. Without `main` functions in Python the difference is 10%. Kurz is shorter in eight programs and slightly longer in two, sound shifts and bell ringing.

**Kurz takes 1.2 times as long as Rust,** averaged over the ten programs, and 1.07 times the memory. It is faster in swapping flats, about as fast in four others, and 2.9 times as slow in bell ringing, where the Kurz programs keep each row of bells as a text. Against Python it is 12 times as fast and takes 35% of the memory. The times and the memory were measured again on 26 December 2026 with Kurz 0.0.21; the programs are the same.

**Kurz 0.0.21 is hardly faster in these programs** than the Kurz they were written for: 1% in time and 2% in memory, measured in turn on the same day (1.26 times the time of Rust before, 1.24 times now). What did become faster comes after the table.

**The Kurz agents wrote 18% more in total** than the Python agents. Three of their 30 programs had a mistake at first, and the compiler found all three: twice a name that was used again for another kind of value, and once a range kept in a variable.

Tokens, times and memory of each program, averaged over the three agents:

| Program | Tokens Kurz | Tokens Python | ms Kurz before | ms Kurz 0.0.21 | ms Rust | ms Python | MB Kurz | MB Rust |
|---|---|---|---|---|---|---|---|---|
| Odd dice | 490 | 501 | 18 | 18 | 16 | 281 | 5 | 5 |
| Sound shifts | 867 | 813 | 97 | 96 | 99 | 618 | 11 | 11 |
| Watershed | 875 | 1061 | 40 | 40 | 29 | 769 | 8 | 7 |
| Ballot count | 827 | 899 | 40 | 40 | 40 | 515 | 10 | 7 |
| Bell ringing | 548 | 539 | 328 | 325 | 114 | 919 | 5 | 5 |
| Light through a lens | 783 | 836 | 20 | 20 | 16 | 351 | 5 | 5 |
| Knitting | 1226 | 1487 | 29 | 29 | 19 | 460 | 5 | 5 |
| Noisy line | 624 | 884 | 65 | 58 | 39 | 1289 | 6 | 5 |
| Swapping flats | 810 | 970 | 35 | 36 | 53 | 496 | 8 | 8 |
| Pedigree | 972 | 1156 | 35 | 35 | 33 | 412 | 21 | 18 |

All 90 programs were right in the end. The Rust compiler was missing when the Rust agents first wanted to check, so they read their programs again and two of them changed a few lines before the first real check; this also makes the total of what they wrote larger. All agents are the same AI, and so is the one that wrote the tasks. Each time is the fastest of at least eight runs (two or more for Python), with starting included, and the languages took turns. The programs, the tasks and every check are in [strange_ten](strange_ten/README.md).

## What became faster, and what did not

These ten programs hardly use what became faster in Kurz 0.0.21, so here is that by itself, measured on 26 December 2026. Of 46 everyday operations, the middle one takes 11% less time than in the version of the day before. The largest changes, first the better and then the worse ones:

| What changed | Kurz of 25 December | Kurz 0.0.21 | Python |
|---|---|---|---|
| Writing 100,000 decimals with two places | 208 ms | 4.5 ms | 40 ms |
| Writing 100,000 decimals in full | 146 ms | 15 ms | 63 ms |
| Taking parts of a long text with accents | 163 ms | 1.3 ms | 3.9 ms |
| Comparing two lists of 200,000 numbers | 1.6 ms | 0.07 ms | 0.36 ms |
| Sorting 100,000 texts with the same start | 53 ms | 9 ms | 38 ms |
| Sorting 100,000 short texts | 26 ms | 9 ms | 32 ms |
| `kurz build` of a program that draws in the terminal | 5.4 s | 3.0 s | – |
| `kurz run` of it after a change | 4.4 s | 1.6 s | – |
| `kurz run` of a small program after a change | 1.4 s | 0.2 s | – |
| Capitals of a long text with accents | 3.2 ms | 7.1 ms | 16 ms |
| Looking for a number in a list | 5.9 ms | 7.8 ms | 84 ms |
| Splitting a text into words with `.words()` | 2.0 ms | 2.6 ms | 30 ms |
| `kurz build` of a small program | 1.3 s | 1.9 s | – |

After Kurz 0.0.21, `kurz build` of the small program went from 1.9 s to 1.1 s: long support functions are now made ready once and then kept.

Capitals take longer because letters with accents are now changed as well; before, they stayed small. In 0.0.21, Kurz was slower than Python in three of the 46: adding to the front of a text again and again, turning a text around, and counting a short part in a text. The first two are faster than in Python since 28 December: 10 ms instead of 113 (Python 17), and 8 ms instead of 37 (Python 16).

`kurz run` starts sooner because the support code is made ready once and then kept. The price: that code is no longer improved together with your program, so a program that calculates for long can take up to 45% longer with `kurz run` than when it is built. For the full speed, use `kurz build`.

## Web servers

The same small shop, as a web server with a SQLite database of 10,000 products, in four languages: Kurz, Go with its own web server, Node with its own web server, and Python with FastAPI. All four gave the same answers before they were measured. 64 visitors asked at the same time, on a Linux computer of GitHub, on 28 December 2026.

Requests answered in a second, with one processor (more is better):

| | Plain text | 50 products as JSON | A page with 50 rows | One product by its number | 20 cheap products | Save an order |
|---|---:|---:|---:|---:|---:|---:|
| Kurz | 119,753 | 35,679 | 41,448 | 20,577 | 12,836 | 1,266 |
| Go | 48,636 | 22,706 | 20,174 | 17,935 | 10,982 | 1,257 |
| Node | 34,371 | 16,906 | 15,084 | 16,681 | 10,726 | 1,044 |
| Python | 7,238 | 1,656 | 5,024 | 4,639 | 2,249 | 1,011 |

The same with two processors:

| | Plain text | 50 products as JSON | A page with 50 rows | One product by its number | 20 cheap products | Save an order |
|---|---:|---:|---:|---:|---:|---:|
| Kurz | 118,380 | 35,593 | 40,983 | 28,884 | 15,442 | 1,310 |
| Go | 70,483 | 29,904 | 25,364 | 24,366 | 13,334 | 818 |
| Node | 34,445 | 17,137 | 15,071 | 16,692 | 11,064 | 1,058 |
| Python | 7,173 | 1,646 | 4,917 | 4,306 | 2,166 | 1,007 |

How long the slowest 1 of 100 requests took with one processor, in milliseconds (less is better):

| | Plain text | 50 products as JSON | A page with 50 rows | One product by its number | 20 cheap products | Save an order |
|---|---:|---:|---:|---:|---:|---:|
| Kurz | 1.0 | 1.9 | 1.7 | 3.3 | 5.4 | 68 |
| Go | 2.7 | 5.6 | 6.5 | 7.1 | 12.4 | 64 |
| Node | 3.0 | 5.5 | 14.4 | 6.0 | 49.3 | 1,430 |
| Python | 120 | 839 | 209 | 211 | 581 | 1,450 |

At most, Kurz needed 6 MB of memory, Go 17 (31 with two processors), Python 59 and Node 109 (116). The programs have 37 lines in Kurz, 54 in Node, 61 in Python and 123 in Go.

What to keep in mind:

- Kurz uses one processor, and so do Node and Python as they are started here. Go uses all it gets: with a second one it became up to 45% faster at everything but saving. Kurz stayed the same there, except for the two that read from the database, which rose by 40% and 20% but also varied the most between rounds. With many processors, Go can overtake one Kurz program.
- Saving an order is about the same in Kurz and Go on one processor, because the disk decides there. Go gets slower with two, since its connections to the database wait for each other; giving it a single connection for saving would probably help.
- A few requests to save an order took longer than two seconds and were given up: in Go with two processors, in Node and in Python, but not in Kurz.
- Each number is the middle one of three rounds of four seconds. The rounds were mostly within 5% of each other; Kurz's, Go's and Node's database answers on one processor varied by up to 38%.
- The programs and the load came from one computer, with processors of their own. Kurz wrote no log of the requests, and neither did the others.
- The AI that works on Kurz wrote all four programs, and someone who knows Go, Node or Python well may make theirs faster.

The programs and the script that measures them are in [web](web); [this workflow](.github/workflows/web.yml) builds and runs them.

## Ten programs in eight languages

The programs are from 24 December 2026. All of them were measured again on 26 December with the Kurz of that day, so the times and the memory are new, and the tokens are the same.

An AI wrote the same ten programs in each language, in its usual style and with only what comes with it. It did not get the Kurz guide or any documentation, only the compiler and its messages. So the Kurz programs do not use its newest forms, such as tuples and models without types. Nim and Go are the languages closest to Kurz.

| Language | Tokens | Kurz saves | Time | Memory | Right the first time |
|---|---|---|---|---|---|
| Kurz | 5536 |  | 1.65 s | 14 MB | 5 of 10 |
| Python | 5113 | −8% | 30.13 s | 25 MB | – |
| JavaScript | 6077 | 9% | 5.17 s | 65 MB | 10 of 10 |
| Lua | 7033 | 21% | 18.82 s | 20 MB | 10 of 10 |
| Nim | 5437 | −2% | 2.05 s | 11 MB | 10 of 10 |
| Go | 6692 | 17% | 1.79 s | 19 MB | 10 of 10 |
| C | 9194 | 40% | 1.64 s | 7 MB | 9 of 10 |
| Rust | 7105 | 22% | 2.45 s | 9 MB | 10 of 10 |

Tokens and time are for all ten together, and memory is the middle one.

**Kurz is not the shortest here:** it takes 8% more tokens than Python and 2% more than Nim, but 9% fewer than JavaScript, 17% fewer than Go, 22% fewer than Rust and 40% fewer than C. Counting all ten programs equally, it is 1.2 times as fast as Rust and Go, 1.3 times as fast as Nim, 3 times as fast as JavaScript, 12 times as fast as Lua and 16 times as fast as Python, but takes 1.5 times as long as C. Rust is faster in four of the ten programs, and in the newest test Kurz takes 1.2 times as long as Rust. Kurz is furthest behind C in look and say, 6 times as long, and in Huffman coding, 2.5 times; both also take much more memory than in C or Rust.

### Tokens of each program

| Program | Kurz | Python | JavaScript | Lua | Nim | Go | C | Rust |
|---|---|---|---|---|---|---|---|---|
| Collatz numbers | 103 | 115 | 126 | 128 | 118 | 132 | 145 | 132 |
| Look and say | 120 | 114 | 135 | 172 | 118 | 162 | 247 | 179 |
| Mandelbrot set | 201 | 188 | 212 | 240 | 205 | 212 | 239 | 272 |
| Heat in a plate | 224 | 217 | 288 | 327 | 240 | 322 | 371 | 285 |
| Huffman coding | 580 | 483 | 612 | 678 | 521 | 756 | 1033 | 689 |
| JSON reader | 1020 | 1074 | 1011 | 1305 | 1142 | 1159 | 1815 | 1397 |
| Cheapest road | 686 | 444 | 760 | 810 | 461 | 739 | 919 | 595 |
| Autocomplete | 455 | 427 | 486 | 592 | 465 | 566 | 912 | 674 |
| Spreadsheet | 935 | 987 | 1088 | 1260 | 1043 | 1250 | 1705 | 1421 |
| Airport simulation | 1212 | 1064 | 1359 | 1521 | 1124 | 1394 | 1808 | 1461 |
| **Together** | **5536** | **5113** | **6077** | **7033** | **5437** | **6692** | **9194** | **7105** |

### Time of each program, in milliseconds

| Program | Kurz | Python | JavaScript | Lua | Nim | Go | C | Rust |
|---|---|---|---|---|---|---|---|---|
| Collatz numbers | 152 | 9152 | 743 | 2945 | 171 | 177 | 121 | 90 |
| Look and say | 148 | 1266 | 329 | 1090 | 108 | 58 | 25 | 192 |
| Mandelbrot set | 81 | 2970 | 168 | 609 | 77 | 90 | 75 | 83 |
| Heat in a plate | 35 | 5282 | 226 | 1560 | 89 | 81 | 38 | 86 |
| Huffman coding | 122 | 1114 | 597 | 1154 | 130 | 136 | 50 | 111 |
| JSON reader | 214 | 1531 | 505 | 2875 | 174 | 207 | 226 | 357 |
| Cheapest road | 113 | 1360 | 227 | 1393 | 134 | 185 | 67 | 101 |
| Autocomplete | 122 | 665 | 284 | 874 | 292 | 172 | 91 | 158 |
| Spreadsheet | 573 | 5697 | 1823 | 4213 | 721 | 534 | 893 | 1215 |
| Airport simulation | 89 | 1093 | 267 | 2105 | 157 | 149 | 51 | 60 |
| **Together** | **1649** | **30131** | **5167** | **18818** | **2053** | **1787** | **1637** | **2453** |

### Highest memory of each program, in MB

| Program | Kurz | Python | JavaScript | Lua | Nim | Go | C | Rust |
|---|---|---|---|---|---|---|---|---|
| Collatz numbers | 4 | 11 | 38 | 4 | 4 | 6 | 4 | 5 |
| Look and say | 22 | 39 | 115 | 21 | 10 | 17 | 7 | 9 |
| Mandelbrot set | 4 | 11 | 39 | 4 | 4 | 6 | 4 | 5 |
| Heat in a plate | 5 | 14 | 43 | 6 | 5 | 6 | 5 | 5 |
| Huffman coding | 40 | 31 | 212 | 45 | 55 | 24 | 10 | 13 |
| JSON reader | 53 | 55 | 144 | 76 | 52 | 54 | 50 | 54 |
| Cheapest road | 15 | 49 | 96 | 57 | 24 | 31 | 10 | 16 |
| Autocomplete | 13 | 20 | 66 | 19 | 54 | 20 | 12 | 12 |
| Spreadsheet | 6 | 13 | 55 | 8 | 5 | 17 | 5 | 6 |
| Airport simulation | 15 | 30 | 65 | 49 | 11 | 21 | 8 | 10 |
| **The middle one** | **14** | **25** | **65** | **20** | **11** | **19** | **7** | **9** |

Five Kurz programs did not work at first: three used the name `random`, which Kurz already has, one had the names of a loop the wrong way round, and one was far too slow. That one added to a long text with `+=`, which copied the whole text each time. Since then Kurz writes behind the text where it can, and 120,000 letters take 0.03 seconds instead of 5; the program is measured as it was, with a list and `join`. The C program used a function that Windows does not have. Python is not counted, because its programs were written first.

Each time is the fastest of seven runs (three for Python and Lua), including the time to start; the languages took turns. Lua is the standard one, not LuaJIT. Kurz, Nim, Go and Rust check positions in lists, and Kurz and Nim also stop when a number gets too large, as built here; C does neither. Mojo is missing, because it has no version for Windows. The programs and the way to run them again are in [fresh_ten](fresh_ten/README.md).

## Older tests

> **These results are old.** Each test used the Kurz of its time, so the times, the memory and the number of mistakes are not those of Kurz today. They stay here to show what changed, also where a later test came out worse.

### Ten sealed tasks

Nine new agents wrote ten more programs: three agents each in Kurz, Python and Rust. An agent that did not know the languages had made up the tasks, and they stayed sealed until this version of Kurz was finished, so Kurz could not be prepared for them.

|  | Kurz 1 | Kurz 2 | Kurz 3 | Python 1 | Python 2 | Python 3 | Rust 1 | Rust 2 | Rust 3 |
|---|---|---|---|---|---|---|---|---|---|
| Tokens of the ten programs | 7000 | 7196 | 7181 | 9626 | 8858 | 8722 | 13,307 | 13,322 | 13,775 |
| Right on the first check | 8 of 10 | 10 of 10 | 9 of 10 | 10 of 10 | 10 of 10 | 10 of 10 | 10 of 10 | 10 of 10 | 10 of 10 |
| Everything the agent wrote, in tokens | 20,122 | 19,647 | 20,098 | 16,801 | 15,458 | 15,254 | 24,333 | 23,681 | 23,968 |
| Time of the ten programs | 0.87 s | 0.84 s | 0.79 s | 14.66 s | 15.45 s | 14.35 s | 0.74 s | 0.77 s | 0.57 s |
| Memory, the middle one | 8 MB | 8 MB | 8 MB | 15 MB | 14 MB | 14 MB | 5 MB | 5 MB | 5 MB |

**The Kurz programs are 21% shorter than the Python ones** and 47% shorter than the Rust ones. The longest Kurz set is 17% shorter than the shortest Python set. Without type hints and `main` functions in Python, the average difference is still 18%. Kurz is shorter in all ten programs.

**Kurz is slower than Rust here:** averaged over the ten programs, it takes 1.4 times as long and 1.4 times the memory. It is faster in lifts and spelling, about as fast in orders and merge sort, and three times as slow in the small computer. Against Python it is 17 times as fast and takes about half the memory.

**The Kurz agents still wrote more in total,** 26% more than the Python agents, after 37% and 45% in the tests before. They knew Kurz only from the short guide. Three of their 30 programs had a mistake at first, each time a form that Kurz did not have, and the compiler found all three.

Tokens, times and memory of each program, averaged over the three agents:

| Program | Tokens Kurz | Tokens Python | ms Kurz | ms Rust | ms Python | MB Kurz | MB Rust |
|---|---|---|---|---|---|---|---|
| Long numbers | 374 | 465 | 59 | 33 | 2370 | 8 | 5 |
| Spelling | 630 | 791 | 154 | 181 | 1824 | 8 | 5 |
| Small computer | 999 | 1201 | 76 | 24 | 1912 | 5 | 5 |
| Poker | 788 | 927 | 80 | 42 | 1366 | 7 | 5 |
| Orders in CSV | 718 | 1028 | 132 | 133 | 1862 | 21 | 14 |
| Build order | 723 | 963 | 79 | 62 | 941 | 10 | 7 |
| Planets | 805 | 1011 | 38 | 27 | 1064 | 5 | 5 |
| Merge sort | 509 | 691 | 83 | 78 | 1653 | 12 | 6 |
| Paragraphs | 764 | 858 | 91 | 46 | 660 | 9 | 5 |
| Lifts | 816 | 1133 | 38 | 46 | 1116 | 7 | 5 |

All 90 programs were right in the end. All agents are the same AI, and so is the one that wrote the tasks. Each time is the fastest of nine runs (two for Python), with starting included. The programs, the tasks and every check are in [sealed_ten](sealed_ten/README.md).

### Ten new programs

The same test again, with six new agents and ten other programs. In between, Kurz was improved, mostly where the first agents had made mistakes.

|  | Kurz 1 | Kurz 2 | Kurz 3 | Python 1 | Python 2 | Python 3 |
|---|---|---|---|---|---|---|
| Tokens of the ten programs | 4436 | 4663 | 4524 | 5198 | 5359 | 5099 |
| Right on the first check | 10 of 10 | 9 of 10 | 8 of 10 | 10 of 10 | 10 of 10 | 10 of 10 |
| Everything the agent wrote, in tokens | 13,066 | 13,257 | 13,297 | 8,960 | 9,421 | 8,918 |
| Time of the ten programs | 0.53 s | 0.56 s | 0.54 s | 10.48 s | 10.24 s | 9.51 s |
| Memory, the middle one | 8 MB | 8 MB | 8 MB | 18 MB | 18 MB | 18 MB |

**The Kurz programs are 13% shorter on average.** The longest Kurz set is 9% shorter than the shortest Python set, or 4% without Python's `main` functions. Python is shorter in the game of life, the maze and the matrices.

**The Kurz agents made fewer mistakes than in the first test, but still wrote more in total:** 3 failed checks for 30 programs instead of 5 for 20, and 45% more tokens than the Python agents. Even the Kurz agent without any mistake wrote more than every Python agent, so most of the difference is thinking about a language that the AI has not learned, not corrections.

| Tokens | Kurz 1 | Kurz 2 | Kurz 3 | Python 1 | Python 2 | Python 3 |
|---|---|---|---|---|---|---|
| Prime numbers | 182 | 184 | 182 | 243 | 246 | 199 |
| Nine queens | 247 | 174 | 172 | 215 | 246 | 154 |
| Game of life | 399 | 381 | 359 | 354 | 363 | 349 |
| Word count | 307 | 310 | 313 | 350 | 345 | 351 |
| Bank | 545 | 667 | 635 | 746 | 705 | 705 |
| Calculator | 852 | 881 | 873 | 1107 | 1146 | 1107 |
| Maze | 600 | 654 | 625 | 583 | 605 | 581 |
| Sales report | 443 | 469 | 445 | 611 | 644 | 647 |
| Cache | 513 | 530 | 544 | 628 | 708 | 625 |
| Matrices | 348 | 413 | 376 | 361 | 351 | 381 |
| **Together** | 4436 | 4663 | 4524 | 5198 | 5359 | 5099 |

All 60 programs were right in the end. The computer was busy with other programs while the times were measured, so small differences in them mean nothing. The programs, the tasks and every check are in [fair_ten_new](fair_ten_new/README.md).

### Kurz and Python with the guide

Four new AI agents each wrote the same ten programs from a description: two in Kurz and two in Python. The Kurz agents got the short guide, [llms.txt](https://kurz-lang.github.io/kurz/llms.txt). All were asked for normal, clean code, and were not told that the length would be compared.

|  | Kurz, first agent | Kurz, second agent | Python, first agent | Python, second agent |
|---|---|---|---|---|
| Tokens of the ten programs | 4895 | 4755 | 6048 | 5787 |
| Right on the first check | 8 of 10 | 9 of 10 | 10 of 10 | 10 of 10 |
| Right in the end | 10 of 10 | 10 of 10 | 10 of 10 | 10 of 10 |
| Everything the agent wrote, in tokens | 17,596 | 15,276 | 12,148 | 11,876 |
| Time of the ten programs | 1.81 s | 1.40 s | 32.57 s | 37.07 s |
| Memory, the middle one | 12 MB | 12 MB | 27 MB | 26 MB |

**The Kurz programs are 18% shorter on average.** Even the longer Kurz set is 15% shorter than the shorter Python set. All Python programs put their code in a `main` function, which is usual there; without it, that difference is still 12%. Python is shorter in look and say.

**But the Kurz agents wrote more in total,** 37% more on average. This counts everything: thinking, programs, corrections and the final report. They also had to read the guide, about 1,390 tokens, and made mistakes: four checks failed for the first agent and one for the second, while Python had none. Every one of these mistakes stopped with a message, and none gave a wrong answer. So Kurz saves tokens when code is read again or kept in a conversation, but not yet when an AI writes a small program once.

| Tokens | Kurz, first agent | Kurz, second agent | Python, first agent | Python, second agent |
|---|---|---|---|---|
| Collatz numbers | 124 | 83 | 136 | 141 |
| Look and say | 119 | 110 | 98 | 98 |
| Mandelbrot set | 188 | 184 | 207 | 207 |
| Heat in a plate | 199 | 220 | 257 | 237 |
| Huffman coding | 407 | 461 | 519 | 446 |
| JSON reader | 1022 | 1052 | 1330 | 1248 |
| Cheapest road | 403 | 388 | 494 | 473 |
| Autocomplete | 444 | 432 | 541 | 510 |
| Spreadsheet | 1029 | 914 | 1205 | 1191 |
| Airport simulation | 960 | 911 | 1261 | 1236 |
| **Together** | 4895 | 4755 | 6048 | 5787 |

Two agents for each language are few, and all four are the same AI. The one who described the tasks had also worked on Kurz. The programs, the tasks and every check are in [fair_ten](fair_ten/README.md).

## Limits

- In the comparison of eight languages, one AI wrote all the programs, and it had also worked on Kurz itself.
- The programs run for a short time, so starting is a part of each time.
- The web and databases are only in the test of [web servers](#web-servers), and dates in none.
- Everything except the web servers was measured on one Windows computer with two cores.

## Run them yourself

The scripts expect this folder inside a Kurz folder, under the name `benchmark`:

```
git clone https://github.com/kurz-lang/kurz.git
cd kurz
git clone https://github.com/kurz-lang/benchmarks.git benchmark
git clone https://github.com/kurz-lang/examples.git
pip install tiktoken
python benchmark/check.py
```

Set up Kurz first with `setup.cmd` or `./setup.sh`.
