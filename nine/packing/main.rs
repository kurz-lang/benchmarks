// Packs 2 MB with LZ77: a part that was there before becomes its distance and length. Then unpacks it.
const SIZE: usize = 2000000;

struct Random(i64);

impl Random {
    fn next(&mut self, limit: i64) -> usize {
        self.0 = self.0 * 16807 % 2147483647;
        (self.0 % limit) as usize
    }
}

fn made() -> Vec<u8> {
    let mut random = Random(11);
    let words: Vec<Vec<u8>> = (0..500)
        .map(|_| {
            let length = 2 + random.next(8);
            (0..length).map(|_| 97 + random.next(26) as u8).collect()
        })
        .collect();
    let mut data = Vec::with_capacity(SIZE + 16);
    while data.len() < SIZE {
        data.extend_from_slice(&words[random.next(500)]);
        data.push(32);
    }
    data.truncate(SIZE);
    data
}

fn place_of(p: &[u8]) -> usize {
    let value = p[0] as u32 | (p[1] as u32) << 8 | (p[2] as u32) << 16;
    (value.wrapping_mul(506832829) >> 17) as usize
}

// A bit in front of each group of 8 parts tells whether it is a byte, or two bytes of distance and one of length.
fn pack(data: &[u8]) -> Vec<u8> {
    let mut last = vec![0u32; 32768]; // the position + 1
    let mut out = Vec::with_capacity(data.len() / 2);
    let (mut flags, mut parts, mut i) = (0, 0, 0);
    while i < data.len() {
        if parts % 8 == 0 {
            flags = out.len();
            out.push(0);
        }
        let here = &data[i..];
        let (mut length, mut distance) = (0, 0);
        if here.len() >= 3 {
            let place = place_of(here);
            let before = last[place] as usize;
            distance = i + 1 - before;
            if before > 0 && distance < 65536 {
                length = here.iter().take(255).zip(&data[before - 1..]).take_while(|(x, y)| x == y).count();
            }
            last[place] = i as u32 + 1;
        }
        if length >= 4 {
            out[flags] |= 1 << (parts % 8);
            out.extend_from_slice(&(distance as u16).to_le_bytes());
            out.push(length as u8);
            i += length;
        } else {
            out.push(here[0]);
            i += 1;
        }
        parts += 1;
    }
    out
}

fn unpack(packed: &[u8]) -> Vec<u8> {
    let mut out = Vec::with_capacity(SIZE);
    let mut i = 0;
    while i < packed.len() {
        let flags = packed[i];
        i += 1;
        for bit in 0..8 {
            if i >= packed.len() {
                break;
            }
            if flags >> bit & 1 == 1 {
                let from = out.len() - u16::from_le_bytes([packed[i], packed[i + 1]]) as usize;
                for j in from..from + packed[i + 2] as usize {
                    out.push(out[j]);
                }
                i += 3;
            } else {
                out.push(packed[i]);
                i += 1;
            }
        }
    }
    out
}

fn main() {
    let data = made();
    for round in 1..=5 {
        let packed = pack(&data);
        let back = unpack(&packed);
        assert_eq!(back.len(), SIZE);
        if round == 5 {
            let sum = packed.iter().fold(0u64, |sum, &x| (sum * 31 + x as u64) % 1000000007);
            println!("{} bytes became {} check {} {}", data.len(), packed.len(), sum, back == data);
        }
    }
}
