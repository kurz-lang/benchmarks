// Words with the same letters belong together.
let seed = 7;
function next(limit) {
  seed = (seed * 16807) % 2147483647;
  return seed % limit;
}

const LETTERS = "aeinorst";
function word() {
  const length = 3 + next(4);
  let letters = "";
  for (let i = 0; i < length; i++) letters += LETTERS[next(8)];
  return letters;
}

const all = new Set();
for (let i = 0; i < 200000; i++) all.add(word());
const words = [...all];
const groups = new Map();
for (const each of words) {
  const key = [...each].sort().join("");
  if (!groups.has(key)) groups.set(key, []);
  groups.get(key).push(each);
}

const found = [...groups.keys()].filter((key) => groups.get(key).length > 1);
console.log(words.length, "words,", groups.size, "groups,", found.length, "with more than one word");
found.sort((a, b) => groups.get(b).length - groups.get(a).length || (a < b ? -1 : 1));
for (const key of found.slice(0, 10)) {
  const members = groups.get(key).sort();
  console.log(key, members.length, members.slice(0, 4).join(" "));
}
