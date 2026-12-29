// Merges the meetings of each person, and finds times when a whole group is free.
struct Random(i64);

impl Random {
    fn next(&mut self, limit: i64) -> i64 {
        self.0 = self.0 * 16807 % 2147483647;
        self.0 % limit
    }
}

fn merged(mut times: Vec<(i64, i64)>) -> Vec<(i64, i64)> {
    times.sort();
    let mut result: Vec<(i64, i64)> = Vec::new();
    for (start, end) in times {
        match result.last_mut() {
            Some(last) if start <= last.1 => last.1 = last.1.max(end),
            _ => result.push((start, end)),
        }
    }
    result
}

fn clock(minute: i64) -> String {
    format!("{:02}:{:02}", minute / 60, minute % 60)
}

const DAYS: i64 = 60;

fn main() {
    let mut random = Random(99);
    let mut people = Vec::new();
    for _ in 0..3000 {
        let mut times = Vec::new();
        for _ in 0..200 {
            let start = random.next(DAYS * 1440);
            times.push((start, start + 15 + random.next(6) * 15));
        }
        people.push(merged(times));
    }
    let total: i64 = people.iter().flatten().map(|(start, end)| end - start).sum();
    println!("busy minutes {}", total);

    let mut slots = 0;
    let mut minutes = 0;
    for (group, members) in people.chunks(5).enumerate() {
        let busy = merged(members.concat());
        let mut i = 0;
        for day in 0..DAYS {
            let mut free_from = day * 1440 + 540;
            let closing = day * 1440 + 1020;
            while i < busy.len() && busy[i].1 <= free_from {
                i += 1;
            }
            while free_from < closing {
                let until = if i < busy.len() { busy[i].0.min(closing) } else { closing };
                if until - free_from >= 30 {
                    slots += 1;
                    minutes += until - free_from;
                    if group == 0 && day < 4 {
                        println!("day {}: {}-{}", day + 1, clock(free_from % 1440), clock(until % 1440));
                    }
                }
                if i == busy.len() || busy[i].0 >= closing {
                    break;
                }
                free_from = free_from.max(busy[i].1);
                i += 1;
            }
            // the last meeting can go on until the next day
            if i > 0 {
                i -= 1;
            }
        }
    }
    println!("free {} times, {} minutes", slots, minutes);
}
