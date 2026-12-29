// Words with the same letters belong together.
use std::cmp::Reverse;
use std::collections::{HashMap, HashSet};

struct Random(i64);

impl Random {
    fn next(&mut self, limit: i64) -> i64 {
        self.0 = self.0 * 16807 % 2147483647;
        self.0 % limit
    }

    fn word(&mut self) -> String {
        let length = 3 + self.next(4);
        (0..length).map(|_| b"aeinorst"[self.next(8) as usize] as char).collect()
    }
}

fn main() {
    let mut random = Random(7);
    let mut seen = HashSet::new();
    let mut words = Vec::new();
    for _ in 0..200000 {
        let word = random.word();
        if seen.insert(word.clone()) {
            words.push(word);
        }
    }
    let mut groups: HashMap<String, Vec<&String>> = HashMap::new();
    for word in &words {
        let mut letters: Vec<char> = word.chars().collect();
        letters.sort();
        groups.entry(letters.into_iter().collect()).or_default().push(word);
    }
    let mut found: Vec<&String> = groups.keys().filter(|key| groups[*key].len() > 1).collect();
    println!("{} words, {} groups, {} with more than one word", words.len(), groups.len(), found.len());
    found.sort_by_key(|key| (Reverse(groups[*key].len()), *key));
    for key in found.iter().take(10) {
        let mut members = groups[*key].clone();
        members.sort();
        let first: Vec<&str> = members.iter().take(4).map(|word| word.as_str()).collect();
        println!("{} {} {}", key, members.len(), first.join(" "));
    }
}
