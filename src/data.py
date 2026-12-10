import chess, chess.svg, json, base64, re

G = [
 dict(id="raid", you="w", name="The four-move raid", short="Raid", tag="White · beginner opponents",
  sub="You play White. Queen and bishop gang up on f7.",
  profile="Beginners answer 1.e4 with 1...e5 and develop knights the moment a piece looks threatening. They react to what attacks them and forget what you are aiming at.",
  risk="Low risk, quick payoff. Against a careful player who answers 3.Qh5 with ...g6 or ...Qe7 you are about equal, so don't force it: switch to normal development.",
  cheat=[["1...e5","2.Bc4, then 3.Qh5 to aim two pieces at f7"],["3...Nf6 (attacks queen)","4.Qxf7# checkmate"],["3...g6 (kicks queen)","4.Qf3, same threat from another square"],["4...Nd4 (attacks queen)","5.Qxf7# checkmate"],["4...Nf6 or ...Qe7 / ...Qf6","Trap over: Ne2, Nbc3, d3, castle"]],
  lines=[
   dict(name="They take the bait", moves=[
    ("e4","Grab the centre and open two diagonals at once: one for the queen (d1 to h5) and one for the bishop (f1 to c4). Like opening two doors in a hallway."),
    ("e5","The most popular reply at every level: they copy you."),
    ("Bc4!","The bishop aims at f7, the weakest square in Black's camp, guarded only by the king. Think of f7 as the cracked window in their house."),
    ("Nc6","A natural developing move that defends e5. Nothing wrong yet."),
    ("Qh5!","Second attacker on f7. Bishop and queen both aim at it and only the king defends it: two attackers against one defender. The queen also hits e5."),
    ("Nf6??","Their thinking: 'Attack the queen and develop at the same time!' It feels active, but it ignores the threat on f7. This is the blunder you are fishing for."),
    ("Qxf7#","The queen lands on f7, protected by the bishop, so the king can't take her. Every neighbouring square is either blocked by Black's own pieces or covered by the queen. Checkmate in four moves."),
   ]),
   dict(name="They block with ...g6", moves=[
    ("e4",None),("e5",None),("Bc4!",None),("Nc6",None),("Qh5!",None),
    ("g6","The correct defence: a pawn kicks the queen and blocks her diagonal to f7. A slightly better player finds this."),
    ("Qf3!","Don't panic and don't retreat home. Step sideways to f3 and repeat the same threat: queen on the f-file plus bishop still aim at f7."),
    ("Nd4??","Their thinking: 'Jump forward, attack the queen and fork c2!' Very tempting and very common. f7 is forgotten again."),
    ("Qxf7#","Same picture, same mate. The g6 pawn even took away a square the king might have wanted."),
   ]),
   dict(name="They defend properly", moves=[
    ("e4",None),("e5",None),("Bc4!",None),("Nc6",None),("Qh5!",None),("g6",None),("Qf3!",None),
    ("Nf6","Solid: the knight blocks the f-file and guards f7. The raid is over, and that's fine. You lost nothing."),
    ("Ne2","Develop the knight to e2, not f3, so the queen keeps her spot. From here it's normal chess."),
    ("d6","Black frees the light-squared bishop."),
    ("Nbc3","Develop the other knight toward the centre."),
    ("Bg7","Black tucks the bishop behind the g6 pawn."),
    ("d3","Open the c1 bishop, then castle next. The position is about equal: you did no damage to yourself and you gave them a chance to blunder."),
   ]),
  ]),
 dict(id="legal", you="w", name="Légal's queen sacrifice", short="Légal", tag="White · beginner opponents",
  sub="You play White. Offer your queen, mate with three minor pieces.",
  profile="Beginners love to pin a knight to the queen with ...Bg4, and once they pin they keep the pin. When a queen is offered they almost always grab it.",
  risk="Even if they refuse the bait you come out a pawn up (engine: about +1.8). The trap only works when Black plays ...d6 and ...Bg4 early, which is very common below club level.",
  cheat=[["2...Nc6 3...d6","4.Nc3, invite the pin"],["4...Bg4 (pins your knight)","5.h3, ask the bishop a question"],["5...Bh5 (keeps the pin)","6.Nxe5!! offer the queen"],["6...Bxd1 (grabs queen)","7.Bxf7+ Ke7 8.Nd5# checkmate"],["6...Nxe5","7.Qxh5 Nxc4 8.Qb5+ and 9.Qxc4, pawn up"],["5...Bxf3","6.Qxf3, eyes f7, slightly better"]],
  lines=[
   dict(name="They grab the queen", moves=[
    ("e4","Centre first."),("e5","The mirror reply."),
    ("Nf3","Develop with a threat: the knight attacks e5."),
    ("Nc6","Defend e5. By far the most common move here."),
    ("Bc4","The Italian Game. The bishop aims at f7 again: it's the target in almost every quick attack against 1...e5."),
    ("d6","Cautious beginner move: it supports e5 and opens the c8 bishop. A little passive."),
    ("Nc3","Develop, guard e4, and quietly prepare Nd5 for later."),
    ("Bg4","The pin! Their thinking: 'Your f3 knight can't move or you lose your queen.' Beginners love this move."),
    ("h3","Ask the bishop a question: take the knight or step back?"),
    ("Bh5?","They keep the pin. This is the moment you were waiting for."),
    ("Nxe5!!","Break the 'pin' anyway! A pin to the queen is not absolute: the knight is allowed to move, it just costs the queen. Like a dog tied to a fence: it can't run off, but it can still bite. Now e5 and f7 are both under fire."),
    ("Bxd1??","Their thinking: 'A free queen!' This is the bait being swallowed."),
    ("Bxf7+","Check from the bishop, protected by the e5 knight, so the king can't capture it."),
    ("Ke7","Forced. d7 is covered by the e5 knight, f8 and d8 are blocked by their own pieces. e7 is the only square."),
    ("Nd5#","The knight jumps in with check. e6 and e8 are covered by the bishop, d7 by the e5 knight, f6 by this knight, and everything else is blocked by Black's own army. Three minor pieces beat a queen: checkmate."),
   ]),
   dict(name="They take the knight", moves=[
    ("e4",None),("e5",None),("Nf3",None),("Nc6",None),("Bc4",None),("d6",None),("Nc3",None),("Bg4",None),("h3",None),("Bh5?",None),("Nxe5!!",None),
    ("Nxe5","The best defence. Don't worry, you planned for this too."),
    ("Qxh5","The queen takes the bishop that was pinning. Material is level for a moment."),
    ("Nxc4","They grab your bishop."),
    ("Qb5+","Fork: check to the king and an attack on the c4 knight at the same time."),
    ("c6","They must deal with the check first."),
    ("Qxc4","Collect the knight. Result: you're a pawn up with faster development (engine: about +1.8). Castle next and keep pressing."),
   ]),
   dict(name="They swap on f3", moves=[
    ("e4",None),("e5",None),("Nf3",None),("Nc6",None),("Bc4",None),("d6",None),("Nc3",None),("Bg4",None),("h3",None),
    ("Bxf3","A sensible choice: they give up the bishop rather than retreat."),
    ("Qxf3","Take back with the queen. Now queen and bishop both eye f7 again and you have the two bishops. Slightly better for you: continue with d3, Be3, castle, and look for Nd5."),
   ]),
  ]),
 dict(id="shilling", you="b", name="The greedy-knight trap", short="Black trap", tag="Black vs 1.e4 · beginner opponents",
  sub="You play Black. Punish the beginner who grabs a free pawn.",
  profile="As White, beginners nearly always start 1.e4, 2.Nf3, 3.Bc4, then take any pawn that looks free and any fork that looks juicy.",
  risk="This is a gamble. If they don't take the pawn (4.Nxd4 or 4.O-O) you are about a pawn worse (engine: about −1.1). Use it against beginners and in fast games, not against strong players.",
  cheat=[["1.e4 2.Nf3 3.Bc4","3...Nd4!? set the bait"],["4.Nxe5 (takes pawn)","4...Qg5! hits e5 and g2"],["5.Nxf7 (forks queen and rook)","5...Qxg2 6.Rf1 Qxe4+ 7.Be2 Nf3#"],["7.Qe2 instead","7...Nxe2, you win the queen"],["5.Bxf7+","5...Kd8! then ...Qxe5, knight up"],["4.Nxd4 or 4.O-O","Trap off: ...Nf6, ...Bc5, castle"]],
  lines=[
   dict(name="They take everything", moves=[
    ("e4","The most common first move at every level."),
    ("e5","Mirror it: claim your share of the centre."),
    ("Nf3","Attacks e5."),
    ("Nc6","Defend e5."),
    ("Bc4","There it is: the beginner trio e4, Nf3, Bc4. You guessed their opening."),
    ("Nd4!?","The bait. Your knight jumps forward and leaves e5 'hanging'. From White's chair it looks like a free pawn."),
    ("Nxe5?","Their thinking: 'Free pawn, and I'm attacking f7 twice!' They took the bait."),
    ("Qg5!","A two-pronged fork: the queen attacks the knight on e5 and the g2 pawn that shields the rook on h1."),
    ("Nxf7??","Their thinking: 'Fork your queen and rook!' It looks crushing, but they are ignoring your attack."),
    ("Qxg2","Ignore the fork. Take g2 and attack the rook on h1."),
    ("Rf1","They save the rook, which also fills the king's f1 escape square."),
    ("Qxe4+","Check. Only two pieces can block on e2. If they block with 7.Qe2, take the queen with 7...Nxe2 and you're a queen up."),
    ("Be2","The usual block, but now the bishop is pinned to its own king by your queen."),
    ("Nf3#","The knight checks from f3. The bishop can't capture because it's pinned, and the king is boxed in by its own queen, pawns, bishop and rook. Checkmate."),
   ]),
   dict(name="They check on f7", moves=[
    ("e4",None),("e5",None),("Nf3",None),("Nc6",None),("Bc4",None),("Nd4!?",None),("Nxe5?",None),("Qg5!",None),
    ("Bxf7+","A better try for White: check first."),
    ("Kd8!","Go to d8, not e7. On e7 White gets strong play after castling. Your queen still hits e5 and g2."),
    ("O-O","They protect g2 by castling."),
    ("Qxe5","Collect the knight. You're a knight up for two pawns (engine: about −0.8, better for you). Next: ...Qf6 or ...Nf6, and hunt the bishop on f7."),
   ]),
   dict(name="They don't bite", moves=[
    ("e4",None),("e5",None),("Nf3",None),("Nc6",None),("Bc4",None),("Nd4!?",None),
    ("Nxd4","The good reply: swap knights."),
    ("exd4","Recapture. White is a little better now (about a pawn's worth). Don't sulk: develop with ...Nf6, ...Bc5 or ...Be7 and castle. You've spent nothing you can't recover against a beginner."),
   ]),
  ]),
]

from new_games import NEW
from master import MASTER
G += NEW + MASTER

def piece_uri(sym):
    s = chess.svg.piece(chess.Piece.from_symbol(sym))
    return "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()

out = []
for g in G:
    base_notes = {}
    lines = []
    for li, L in enumerate(g["lines"]):
        b = chess.Board()
        plies = []
        for i, (san, note) in enumerate(L["moves"]):
            clean = re.sub(r"[!?]+$", "", san)
            mv = b.parse_san(clean)
            if note is None:
                pre = [m[0] for m in L["moves"][:i+1]]
                note = next(pl["plies"][i]["note"] for pl in lines if len(pl["plies"])>i and [p["san"]+p["ann"] for p in pl["plies"][:i+1]]==pre)
            if li == 0:
                base_notes[i] = note
            b.push(mv)
            ann = san[len(clean):]
            plies.append(dict(san=clean, ann=ann, f=chess.square_name(mv.from_square), t=chess.square_name(mv.to_square),
                              fen=b.board_fen(), note=note, chk=b.is_check(), mate=b.is_checkmate(),
                              ksq=chess.square_name(b.king(b.turn)) if b.is_check() else None))
        lines.append(dict(name=L["name"], plies=plies, mate=b.is_checkmate()))
        if L["name"] and li == 0: assert b.is_checkmate(), g["id"]
    gg = {k: g[k] for k in ("id","you","name","short","tag","sub","profile","risk","cheat")}
    # merge every line into one tree: shared opening moves become one trunk, divergences become branch points
    nodes = [dict(kids=[], ply=0)]
    tl = []
    for L in lines:
        cur = 0; path = []
        for pl in L["plies"]:
            nxt = next((k for k in nodes[cur]["kids"] if nodes[k]["san"] == pl["san"]), None)
            if nxt is None:
                n = dict(pl); n["kids"] = []; n["ply"] = nodes[cur]["ply"] + 1; n["par"] = cur
                nodes.append(n); nxt = len(nodes) - 1; nodes[cur]["kids"].append(nxt)
            else:
                assert nodes[nxt]["fen"] == pl["fen"]
            cur = nxt; path.append(cur)
        nodes[cur]["end"] = dict(name=L["name"], mate=L["mate"])
        tl.append(dict(name=L["name"], mate=L["mate"], path=path))
    assert all((not n["kids"]) == ("end" in n) for n in nodes[1:]), g["id"]
    gg["nodes"] = nodes
    gg["lines"] = tl
    out.append(gg)

pieces = {s: piece_uri(s) for s in "KQRBNPkqrbnp"}
json.dump(dict(games=out, pieces=pieces), open("data.json","w"))
print("ok", [ (g["id"], len(g["nodes"])-1, "nodes", [ (l["name"], len(l["path"]), l["mate"]) for l in g["lines"]]) for g in out])
for g in out:
    print(g["id"], "branch points:", [(n["ply"], n["san"], len(n["kids"])) for n in g["nodes"] if len(n["kids"])>1])
