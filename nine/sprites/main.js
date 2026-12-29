// 250 half transparent balls of 32 x 32 fly over a picture of 320 x 240, for 80 pictures.
const [WIDTH, HEIGHT, SIZE] = [320, 240, 32];
let seed = 77;
function next(limit) {
  seed = (seed * 16807) % 2147483647;
  return seed % limit;
}

// Each point holds how solid it is (0 to 255) in front of its color
function made(color) {
  return Uint32Array.from({ length: SIZE * SIZE }, (_, i) => {
    const far = ((i % SIZE) - 16) ** 2 + (Math.floor(i / SIZE) - 16) ** 2;
    return far < 256 ? ((255 - Math.floor((far * 3) / 4)) << 24) | color : 0;
  });
}

const looks = [];
for (let i = 0; i < 6; i++) looks.push(made(next(0x1000000)));
const sprites = [];
for (let i = 0; i < 250; i++) {
  sprites.push({ x: next(WIDTH), y: next(HEIGHT), dx: next(7) - 3, dy: next(7) - 3, look: looks[next(6)] });
}
const screen = new Uint32Array(WIDTH * HEIGHT);

function draw({ x, y, look }) {
  const left = x - 16;
  const top = y - 16;
  const [first, last] = [Math.max(0, -left), Math.min(SIZE, WIDTH - left)];
  const end = Math.min(SIZE, HEIGHT - top);
  for (let row = Math.max(0, -top); row < end; row++) {
    for (let column = first; column < last; column++) {
      const color = look[row * SIZE + column];
      const solid = color >>> 24;
      if (solid) {
        const place = (top + row) * WIDTH + left + column;
        const old = screen[place];
        const redBlue = (((color & 0xff00ff) * solid + (old & 0xff00ff) * (256 - solid)) >>> 8) & 0xff00ff;
        const green = (((color & 0x00ff00) * solid + (old & 0x00ff00) * (256 - solid)) >>> 8) & 0x00ff00;
        screen[place] = redBlue | green;
      }
    }
  }
}

let sum = 0;
for (let picture = 0; picture < 80; picture++) {
  for (let i = 0; i < screen.length; i++) screen[i] = Math.floor(i / WIDTH / 2) * 0x000101;
  for (const sprite of sprites) {
    draw(sprite);
    sprite.x += sprite.dx;
    sprite.y += sprite.dy;
    if (sprite.x < 0 || sprite.x >= WIDTH) sprite.dx = -sprite.dx;
    if (sprite.y < 0 || sprite.y >= HEIGHT) sprite.dy = -sprite.dy;
  }
  for (let i = 0; i < screen.length; i += 97) sum = (sum * 31 + screen[i]) % 1000000007;
}
console.log("check", sum);
