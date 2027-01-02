# kolaj.sh çıktı sütun gen yük dosya...
o=$1;c=$2;w=$3;h=$4;shift 4;f=$PWD/_$o.html
{ echo "<body style='margin:0;background:#888;display:grid;gap:10px;grid-template-columns:repeat($c,1fr)'>";for i in "$@";do echo "<img style='width:100%' src='$i'>";done;} >$f
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --user-data-dir=$(mktemp -d) --window-size=$w,$h --screenshot=$PWD/$o.png file://$f >/dev/null 2>&1 &
p=$!;for i in $(seq 40);do sleep .5;[ -s $o.png ]&&break;done;sleep .5;kill $p 2>/dev/null;true
