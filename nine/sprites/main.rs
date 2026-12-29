// 250 half transparent balls of 32 x 32 fly over a picture of 320 x 240, for 80 pictures.
const WIDTH: i32 = 320;
const HEIGHT: i32 = 240;
const SIZE: i32 = 32;

struct Sprite {
    x: i32,
    y: i32,
    dx: i32,
    dy: i32,
    look: usize,
}

struct Random(i64);

impl Random {
    fn next(&mut self, limit: i64) -> i32 {
        self.0 = self.0 * 16807 % 2147483647;
        (self.0 % limit) as i32
    }
}

// Each point holds how solid it is (0 to 255) in front of its color
fn made(color: u32) -> Vec<u32> {
    (0..SIZE * SIZE)
        .map(|i| {
            let far = (i % SIZE - 16).pow(2) + (i / SIZE - 16).pow(2);
            if far < 256 { ((255 - far * 3 / 4) as u32) << 24 | color } else { 0 }
        })
        .collect()
}

fn draw(screen: &mut [u32], look: &[u32], left: i32, top: i32) {
    let first = 0.max(-left);
    let last = SIZE.min(WIDTH - left);
    for row in 0.max(-top)..SIZE.min(HEIGHT - top) {
        let colors = &look[(row * SIZE + first) as usize..(row * SIZE + last) as usize];
        let line = (top + row) * WIDTH + left;
        for (place, &color) in screen[(line + first) as usize..(line + last) as usize].iter_mut().zip(colors) {
            let solid = color >> 24;
            if solid > 0 {
                let red_blue = ((color & 0xFF00FF) * solid + (*place & 0xFF00FF) * (256 - solid)) >> 8 & 0xFF00FF;
                let green = ((color & 0x00FF00) * solid + (*place & 0x00FF00) * (256 - solid)) >> 8 & 0x00FF00;
                *place = red_blue | green;
            }
        }
    }
}

fn main() {
    let mut random = Random(77);
    let looks: Vec<Vec<u32>> = (0..6).map(|_| made(random.next(0x1000000) as u32)).collect();
    let mut sprites: Vec<Sprite> = (0..250)
        .map(|_| Sprite {
            x: random.next(WIDTH as i64),
            y: random.next(HEIGHT as i64),
            dx: random.next(7) - 3,
            dy: random.next(7) - 3,
            look: random.next(6) as usize,
        })
        .collect();
    let mut screen = vec![0u32; (WIDTH * HEIGHT) as usize];
    let mut sum = 0u64;
    for _ in 0..80 {
        for (y, line) in screen.chunks_mut(WIDTH as usize).enumerate() {
            line.fill(y as u32 / 2 * 0x000101);
        }
        for sprite in &mut sprites {
            draw(&mut screen, &looks[sprite.look], sprite.x - 16, sprite.y - 16);
            sprite.x += sprite.dx;
            sprite.y += sprite.dy;
            if !(0..WIDTH).contains(&sprite.x) {
                sprite.dx = -sprite.dx;
            }
            if !(0..HEIGHT).contains(&sprite.y) {
                sprite.dy = -sprite.dy;
            }
        }
        for &pixel in screen.iter().step_by(97) {
            sum = (sum * 31 + pixel as u64) % 1000000007;
        }
    }
    println!("check {}", sum);
}
