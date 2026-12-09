# Chuss: checkmate trap trainer

An interactive chess trainer that runs entirely in the browser (one file, no install).

- **The London master system (White):** one setup you can play against almost any reply, with the standard attacks it sets up: the h-file mate, the King's Indian h-pawn storm, and punishing an early ...Qb6. It also shows what to do when the opponent defends well.
- **Traps against beginners:** the four-move raid, Légal's queen sacrifice, and the greedy-knight trap (as Black).
- **They move first (club to expert):** the Siberian trap, the Budapest smother and the King's Gambit ambush, all as Black.

Every line was checked move by move with the Stockfish engine. Each game has a **Study** mode (step back and forth with arrows and notes) and a **Practise** mode (you play your side and the opponent replies).

## Run it
Open `index.html` in any browser, or visit the GitHub Pages site once it's enabled.

## Rebuild from source
`src/` holds the move data and page template. Requires Python with `python-chess`:

```
cd src
python3 data.py   # verifies every line and writes data.json
python3 -c "open('../index.html','w').write(open('template.html').read().replace('__DATA__', open('data.json').read()))"
```

## Credits
Chess piece images by Colin M. L. Burnett (GPL), via python-chess.
