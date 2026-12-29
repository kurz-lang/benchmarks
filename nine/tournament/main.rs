// A chess tournament by the Swiss system: players with equal points meet, and nobody meets the same player twice.
use std::cmp::Reverse;

struct Player {
    id: usize,
    rating: i64,
    points: i64,
    met: Vec<usize>,
    strength: i64,
}

struct Random(i64);

impl Random {
    fn next(&mut self, limit: i64) -> i64 {
        self.0 = self.0 * 16807 % 2147483647;
        self.0 % limit
    }
}

fn play(players: &mut [Player], a: usize, b: usize, random: &mut Random) {
    let chance = (players[a].rating - players[b].rating + 2000) / 4;
    let result = random.next(1000);
    if result < chance - 100 {
        players[a].points += 2;
    } else if result < chance + 100 {
        players[a].points += 1;
        players[b].points += 1;
    } else {
        players[b].points += 2;
    }
    players[a].met.push(b);
    players[b].met.push(a);
}

fn main() {
    let mut random = Random(42);
    let mut players: Vec<Player> = (0..3000)
        .map(|id| Player { id, rating: 1000 + random.next(1500), points: 0, met: Vec::new(), strength: 0 })
        .collect();
    for _ in 0..40 {
        let mut order: Vec<usize> = (0..players.len()).collect();
        order.sort_by_key(|&i| (Reverse(players[i].points), Reverse(players[i].rating), i));
        let mut paired = vec![false; players.len()];
        for i in 0..order.len() {
            if paired[i] {
                continue;
            }
            let a = order[i];
            let mut j = i + 1;
            while j < order.len() && (paired[j] || players[a].met.contains(&order[j])) {
                j += 1;
            }
            if j == order.len() {
                players[a].points += 2;
            } else {
                paired[j] = true;
                play(&mut players, a, order[j], &mut random);
            }
        }
    }
    for i in 0..players.len() {
        players[i].strength = players[i].met.iter().map(|&other| players[other].points).sum();
    }
    players.sort_by_key(|p| (Reverse(p.points), Reverse(p.strength), p.id));
    for (i, p) in players.iter().take(8).enumerate() {
        println!(
            "{:>2}. player {:>4}  rating {}  points {:.1}  strength {:.1}",
            i + 1, p.id, p.rating, p.points as f64 / 2.0, p.strength as f64 / 2.0
        );
    }
    let sum: usize = players.iter().enumerate().map(|(i, p)| (i + 1) * p.id).sum();
    println!("check {}", sum % 1000003);
}
