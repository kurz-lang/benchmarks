// Merges the meetings of each person, and finds times when a whole group is free.
let seed = 99;
function next(limit) {
  seed = (seed * 16807) % 2147483647;
  return seed % limit;
}

function merged(times) {
  const result = [];
  for (const [start, end] of [...times].sort((a, b) => a[0] - b[0] || a[1] - b[1])) {
    const last = result[result.length - 1];
    if (last && start <= last[1]) result[result.length - 1] = [last[0], Math.max(last[1], end)];
    else result.push([start, end]);
  }
  return result;
}

const two = (number) => String(number).padStart(2, "0");
const clock = (minute) => `${two(Math.floor(minute / 60))}:${two(minute % 60)}`;

const DAYS = 60;
const people = [];
for (let i = 0; i < 3000; i++) {
  const times = [];
  for (let j = 0; j < 200; j++) {
    const start = next(DAYS * 1440);
    times.push([start, start + 15 + next(6) * 15]);
  }
  people.push(merged(times));
}
let total = 0;
for (const person of people) for (const [start, end] of person) total += end - start;
console.log("busy minutes", total);

let slots = 0;
let minutes = 0;
for (let first = 0; first < people.length; first += 5) {
  const busy = merged(people.slice(first, first + 5).flat());
  let i = 0;
  for (let day = 0; day < DAYS; day++) {
    let freeFrom = day * 1440 + 540;
    const closing = day * 1440 + 1020;
    while (i < busy.length && busy[i][1] <= freeFrom) i++;
    while (freeFrom < closing) {
      const until = i < busy.length ? Math.min(busy[i][0], closing) : closing;
      if (until - freeFrom >= 30) {
        slots++;
        minutes += until - freeFrom;
        if (first === 0 && day < 4) console.log(`day ${day + 1}: ${clock(freeFrom % 1440)}-${clock(until % 1440)}`);
      }
      if (i === busy.length || busy[i][0] >= closing) break;
      freeFrom = Math.max(freeFrom, busy[i][1]);
      i++;
    }
    // the last meeting can go on until the next day
    if (i > 0) i--;
  }
}
console.log("free", slots, "times,", minutes, "minutes");
