// A walk through a maze in 3D: 300 pictures of 320 x 200, drawn into memory.
const WIDTH: usize = 320;
const HEIGHT: usize = 200;
const SIZE: usize = 16;

struct Random(i64);

impl Random {
    fn next(&mut self, limit: i64) -> i64 {
        self.0 = self.0 * 16807 % 2147483647;
        self.0 % limit
    }
}

struct Camera {
    x: f64,
    y: f64,
    dx: f64,
    dy: f64,
}

fn draw(screen: &mut [u32], maze: &[u8], textures: &[Vec<u32>], column: usize, camera: &Camera) {
    let Camera { x, y, dx, dy } = *camera;
    let side = 1.32 * (column as f64 - WIDTH as f64 / 2.0) / WIDTH as f64;
    let (rx, ry) = (dx - dy * side, dy + dx * side);
    let step_x = if rx == 0.0 { 1e30 } else { (1.0 / rx).abs() };
    let step_y = if ry == 0.0 { 1e30 } else { (1.0 / ry).abs() };
    let (mut map_x, mut map_y) = (x as i32, y as i32);
    let mut to_x = if rx < 0.0 { x - map_x as f64 } else { map_x as f64 + 1.0 - x } * step_x;
    let mut to_y = if ry < 0.0 { y - map_y as f64 } else { map_y as f64 + 1.0 - y } * step_y;
    let way_x = if rx < 0.0 { -1 } else { 1 };
    let way_y = if ry < 0.0 { -1 } else { 1 };
    let (far, dark, kind) = loop {
        let dark = to_y < to_x;
        let far;
        if dark {
            far = to_y;
            to_y += step_y;
            map_y += way_y;
        } else {
            far = to_x;
            to_x += step_x;
            map_x += way_x;
        }
        let kind = maze[map_y as usize * SIZE + map_x as usize];
        if kind != 0 {
            break (far, dark, kind);
        }
    };
    let place = if dark { x + far * rx } else { y + far * ry };
    let texture = &textures[kind as usize - 1];
    let texture_x = (place.fract() * 64.0) as usize;
    let height = (HEIGHT as f64 / far.max(0.01)) as usize / 2 * 2;
    let top = HEIGHT.saturating_sub(height) / 2;
    let bottom = HEIGHT.min((HEIGHT + height) / 2);
    for row in 0..top {
        screen[row * WIDTH + column] = 0x303840;
    }
    for row in top..bottom {
        let color = texture[(2 * row + height - HEIGHT) * 64 / (2 * height) * 64 + texture_x];
        screen[row * WIDTH + column] = if dark { color >> 1 & 0x7F7F7F } else { color };
    }
    for row in bottom..HEIGHT {
        screen[row * WIDTH + column] = 0x605040;
    }
}

fn main() {
    let mut random = Random(3);
    let textures: Vec<Vec<u32>> = (0..4)
        .map(|kind| {
            (0..4096).map(|i| (i % 64 ^ i / 64) * 4 * (0x010000 >> (kind * 8) | 0x000100) | kind * 24).collect()
        })
        .collect();
    let is_edge = |place: usize| place == 0 || place == SIZE - 1;
    let mut maze: Vec<u8> = (0..SIZE * SIZE)
        .map(|i| {
            if is_edge(i % SIZE) || is_edge(i / SIZE) {
                1
            } else if random.next(100) < 20 {
                1 + random.next(4) as u8
            } else {
                0
            }
        })
        .collect();
    for y in 7..10 {
        for x in 7..10 {
            maze[y * SIZE + x] = 0;
        }
    }
    let mut screen = vec![0u32; WIDTH * HEIGHT];
    let mut camera = Camera { x: 8.5, y: 8.5, dx: 1.0, dy: 0.0 };
    let mut sum = 0u64;
    for _ in 0..300 {
        for column in 0..WIDTH {
            draw(&mut screen, &maze, &textures, column, &camera);
        }
        for &pixel in screen.iter().step_by(97) {
            sum = (sum * 31 + pixel as u64) % 1000000007;
        }
        let Camera { x, y, dx, dy } = camera;
        let free = maze[(y + dy * 0.3) as usize * SIZE + (x + dx * 0.3) as usize] == 0;
        if free {
            camera.x += dx * 0.05;
            camera.y += dy * 0.05;
        }
        let turn = if free { 0.02 } else { 0.1 };
        let (turned_x, turned_y) = (dx - dy * turn, dy + dx * turn);
        let length = (turned_x * turned_x + turned_y * turned_y).sqrt();
        camera.dx = turned_x / length;
        camera.dy = turned_y / length;
    }
    println!("at {:.4} {:.4} check {}", camera.x, camera.y, sum);
}
