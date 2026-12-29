// Packs 2 MB with LZ77: a part that was there before becomes its distance and length. Then unpacks it.
const SIZE = 2000000;
let seed = 11;
function next(limit) {
  seed = (seed * 16807) % 2147483647;
  return seed % limit;
}

function made() {
  const words = [];
  for (let i = 0; i < 500; i++) {
    const word = [];
    const length = 2 + next(8);
    for (let j = 0; j < length; j++) word.push(97 + next(26));
    words.push(word);
  }
  const data = new Uint8Array(SIZE + 16);
  for (let size = 0; size < SIZE; ) {
    for (const letter of words[next(500)]) data[size++] = letter;
    data[size++] = 32;
  }
  return data.subarray(0, SIZE);
}

const placeOf = (data, i) => Math.imul(data[i] | (data[i + 1] << 8) | (data[i + 2] << 16), 506832829) >>> 17;

// A bit in front of each group of 8 parts tells whether it is a byte, or two bytes of distance and one of length.
function pack(data) {
  const last = new Int32Array(32768); // the position + 1
  const out = new Uint8Array(Math.ceil((data.length * 9) / 8) + 16);
  let used = 0;
  let flags = 0;
  let parts = 0;
  let i = 0;
  while (i < data.length) {
    if (parts % 8 === 0) flags = used++;
    let length = 0;
    let distance = 0;
    if (i + 3 <= data.length) {
      const place = placeOf(data, i);
      const before = last[place] - 1;
      distance = i - before;
      if (before >= 0 && distance < 65536) {
        const most = Math.min(255, data.length - i);
        while (length < most && data[before + length] === data[i + length]) length++;
      }
      last[place] = i + 1;
    }
    if (length >= 4) {
      out[flags] |= 1 << parts % 8;
      out[used++] = distance & 255;
      out[used++] = distance >> 8;
      out[used++] = length;
      i += length;
    } else out[used++] = data[i++];
    parts++;
  }
  return out.subarray(0, used);
}

function unpack(packed) {
  const out = new Uint8Array(SIZE);
  let used = 0;
  let i = 0;
  while (i < packed.length) {
    const flags = packed[i++];
    for (let bit = 0; bit < 8 && i < packed.length; bit++) {
      if ((flags >> bit) & 1) {
        const distance = packed[i] | (packed[i + 1] << 8);
        for (const end = used + packed[i + 2]; used < end; used++) out[used] = out[used - distance];
        i += 3;
      } else out[used++] = packed[i++];
    }
  }
  return out.subarray(0, used);
}

const data = made();
for (let round = 1; round <= 5; round++) {
  const packed = pack(data);
  const back = unpack(packed);
  if (back.length !== SIZE) throw new Error("wrong length");
  if (round === 5) {
    const sum = packed.reduce((sum, x) => (sum * 31 + x) % 1000000007, 0);
    console.log(data.length, "bytes became", packed.length, "check", sum, Buffer.compare(back, data) === 0);
  }
}
