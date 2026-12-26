# Vedic Math Course

A mental math course in Romanian: 55 concepts, a teaching guide for each, and a Python generator that writes the exercises and the printable materials.

| Multiplying near 100 | Vertically and crosswise |
| --- | --- |
| ![97 times 94](docs/near-100.jpg) | ![21 times 13](docs/crosswise.jpg) |
| **The circle of ten** | **Squares with the duplex** |
| ![Pairs that make ten](docs/circle-of-ten.jpg) | ![213 squared](docs/duplex.jpg) |

## The five steps

| Step | Topics | Concepts |
| --- | --- | ---: |
| 1. Basics | Pairs of ten, all from nine, working from left to right | 9 |
| 2. Multiplication | By 11 and 9, near 100, vertical and crosswise | 15 |
| 3. Division | Direct division, divisibility rules, checking with digit sums | 11 |
| 4. Bar numbers and roots | Bar numbers, decimals, squares, square and cube roots | 12 |
| 5. Elementary algebra | Equations, binomials, systems, Pythagorean triples | 8 |

## Structure

| Folder | Contents |
| --- | --- |
| `Concepte/` | One sheet per concept, with the method, why it works and exercises |
| `Ghiduri de predare/` | One lesson guide per concept, for the teacher |
| `_generator/` | Exercise recipes, printable materials, checks and tests |

Exercises are written into the sheets from a fixed seed, so every build gives the same set. The checker recalculates the equalities in the text.

## Use it

```bash
cd _generator
python -X utf8 -m unittest discover -s teste -t . -q
python -X utf8 verifica_fise.py
python -X utf8 randare.py
```

The guides mention the course's internal abacus levels (R, T and Y) as the starting point for each concept.

## License

Code under MIT. Lessons, texts and images under CC BY-NC-SA 4.0. Details in [LICENSE-CONTENT.md](LICENSE-CONTENT.md).

## Author

Designed by [Cristian Belean](https://cristianbelean.ro) and built with Claude Code and Codex.
