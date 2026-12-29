// A walk through a maze in 3D: 300 pictures of 320 x 200, drawn into memory.
const [WIDTH, HEIGHT, SIZE] = [320, 200, 16];
let seed = 3;
function next(limit) {
  seed = (seed * 16807) % 2147483647;
  return seed % limit;
}

const textures = [0, 1, 2, 3].map((kind) =>
  Uint32Array.from({ length: 4096 }, (_, i) => (((i % 64) ^ (i >> 6)) * 4 * ((0x010000 >> (kind * 8)) | 0x000100)) | (kind * 24))
);
const isEdge = (place) => place === 0 || place === SIZE - 1;
const maze = Uint8Array.from({ length: SIZE * SIZE }, (_, i) =>
  isEdge(i % SIZE) || isEdge(Math.floor(i / SIZE)) ? 1 : next(100) < 20 ? 1 + next(4) : 0
);
for (let y = 7; y < 10; y++) for (let x = 7; x < 10; x++) maze[y * SIZE + x] = 0;

const screen = new Uint32Array(WIDTH * HEIGHT);
let [x, y, dx, dy] = [8.5, 8.5, 1, 0];

function draw(column) {
  const side = (1.32 * (column - WIDTH / 2)) / WIDTH;
  const rx = dx - dy * side;
  const ry = dy + dx * side;
  const stepX = rx === 0 ? 1e30 : Math.abs(1 / rx);
  const stepY = ry === 0 ? 1e30 : Math.abs(1 / ry);
  let mapX = Math.floor(x);
  let mapY = Math.floor(y);
  let toX = rx < 0 ? (x - mapX) * stepX : (mapX + 1 - x) * stepX;
  let toY = ry < 0 ? (y - mapY) * stepY : (mapY + 1 - y) * stepY;
  const wayX = rx < 0 ? -1 : 1;
  const wayY = ry < 0 ? -1 : 1;
  let far = 0;
  let dark = false;
  let kind = 0;
  while (kind === 0) {
    dark = toY < toX;
    if (dark) {
      far = toY;
      toY += stepY;
      mapY += wayY;
    } else {
      far = toX;
      toX += stepX;
      mapX += wayX;
    }
    kind = maze[mapY * SIZE + mapX];
  }
  const place = dark ? x + far * rx : y + far * ry;
  const texture = textures[kind - 1];
  const textureX = Math.floor((place - Math.floor(place)) * 64);
  const height = Math.floor(HEIGHT / Math.max(far, 0.01) / 2) * 2;
  const top = Math.max(0, (HEIGHT - height) / 2);
  const bottom = Math.min(HEIGHT, (HEIGHT + height) / 2);
  for (let row = 0; row < top; row++) screen[row * WIDTH + column] = 0x303840;
  for (let row = top; row < bottom; row++) {
    const color = texture[Math.floor(((2 * row - HEIGHT + height) * 64) / (2 * height)) * 64 + textureX];
    screen[row * WIDTH + column] = dark ? (color >> 1) & 0x7f7f7f : color;
  }
  for (let row = bottom; row < HEIGHT; row++) screen[row * WIDTH + column] = 0x605040;
}

let sum = 0;
for (let picture = 0; picture < 300; picture++) {
  for (let column = 0; column < WIDTH; column++) draw(column);
  for (let i = 0; i < screen.length; i += 97) sum = (sum * 31 + screen[i]) % 1000000007;
  const free = maze[Math.floor(y + dy * 0.3) * SIZE + Math.floor(x + dx * 0.3)] === 0;
  if (free) {
    x += dx * 0.05;
    y += dy * 0.05;
  }
  const turn = free ? 0.02 : 0.1;
  const turnedX = dx - dy * turn;
  const turnedY = dy + dx * turn;
  const length = Math.sqrt(turnedX * turnedX + turnedY * turnedY);
  dx = turnedX / length;
  dy = turnedY / length;
}
console.log(`at ${x.toFixed(4)} ${y.toFixed(4)} check ${sum}`);
