// A chess tournament by the Swiss system: players with equal points meet, and nobody meets the same player twice.
class Player {
  constructor(id, rating) {
    this.id = id;
    this.rating = rating;
    this.points = 0;
    this.met = [];
    this.strength = 0;
  }
}

let seed = 42;
function next(limit) {
  seed = (seed * 16807) % 2147483647;
  return seed % limit;
}

function play(a, b) {
  const chance = Math.floor((a.rating - b.rating + 2000) / 4);
  const result = next(1000);
  if (result < chance - 100) a.points += 2;
  else if (result < chance + 100) {
    a.points += 1;
    b.points += 1;
  } else b.points += 2;
  a.met.push(b.id);
  b.met.push(a.id);
}

const players = [];
for (let i = 0; i < 3000; i++) players.push(new Player(i, 1000 + next(1500)));
for (let round = 0; round < 40; round++) {
  const order = [...players].sort((a, b) => b.points - a.points || b.rating - a.rating || a.id - b.id);
  const paired = new Array(players.length).fill(false);
  for (let i = 0; i < order.length; i++) {
    if (paired[i]) continue;
    const a = order[i];
    let j = i + 1;
    while (j < order.length && (paired[j] || a.met.includes(order[j].id))) j++;
    if (j === order.length) a.points += 2;
    else {
      paired[j] = true;
      play(a, order[j]);
    }
  }
}
for (const player of players) player.strength = player.met.reduce((sum, i) => sum + players[i].points, 0);
const table = [...players].sort((a, b) => b.points - a.points || b.strength - a.strength || a.id - b.id);
table.slice(0, 8).forEach((p, i) => {
  console.log(`${String(i + 1).padStart(2)}. player ${String(p.id).padStart(4)}  rating ${p.rating}  points ${(p.points / 2).toFixed(1)}  strength ${(p.strength / 2).toFixed(1)}`);
});
console.log("check", table.reduce((sum, p, i) => sum + (i + 1) * p.id, 0) % 1000003);
