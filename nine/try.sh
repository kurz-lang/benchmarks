# Runs one program in every language and compares what they show: sh try.sh matrix (TOOLS= a folder with rust/bin and go/bin, if they are not on PATH)
T=${TOOLS:-/nowhere}; d=$1; o=../../cache/nine_$d; mkdir -p $o; f=
for s in main.c main.rs main.go main.js main.py main.kurz low.kurz; do
  [ -f $d/$s ] || continue
  true >$o/o; true >$o/e
  case $s in
    main.c) gcc -O2 -Wall -Wextra -o $o/c.exe $d/$s -lm 2>$o/e && $o/c.exe >$o/o 2>>$o/e;;
    main.rs) PATH=$PATH:$T/rust/bin rustc --edition 2021 -C opt-level=2 -o $o/rs.exe $d/$s 2>$o/e && $o/rs.exe >$o/o 2>>$o/e;;
    main.go) PATH=$PATH:$T/go/bin go build -o $o/go.exe $d/$s 2>$o/e && $o/go.exe >$o/o 2>>$o/e;;
    main.js) node $d/$s >$o/o 2>$o/e;;
    main.py) python $d/$s >$o/o 2>$o/e;;
    *) ../../kurz.exe build $d/$s >$o/e 2>&1 && mv $d/${s%.kurz}.exe $o/ && $o/${s%.kurz}.exe >$o/o 2>>$o/e;;
  esac
  c=$?; tr -d '\r' <$o/o >$o/$s.txt; [ -z "$f" ] && { f=$o/$s.txt; cp $f $d/expected.txt; }
  [ $c = 0 ] && [ -s $o/$s.txt ] && cmp -s $f $o/$s.txt && echo "$d $s same" || { echo "$d $s DIFFERENT ($c)"; tail -8 $o/e; head -3 $o/$s.txt; }
  [ $s != main.kurz ] && [ $s != low.kurz ] && grep -a -m3 -i warning $o/e
done; head -3 $f
