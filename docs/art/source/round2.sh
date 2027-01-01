#!/usr/bin/env bash
# Every new picture for design round 2, two at a time.  B=<path to blender> bash round2.sh <output folder>
set -u; O=$1; mkdir -p "$O"; export B O T=${T:-4} R2=1
c(){ [ -f "$O/$2.png" ] || WHO=$1 POSE=$2 "$B" -t $T -b -P cast.py -- "$O/$2.png" 640 ${Q_:-20}; }
g(){ [ -f "$O/$1-$2.png" ] || WHO=$1 POSE=$2 "$B" -t $T -b -P cast.py -- "$O/$1-$2.png" 640 ${Q_:-20}; }
p(){ [ -f "$O/$2.png" ] || WHAT=$1 "$B" -t $T -b -P places.py -- "$O/$2.png" 1920 24; }
h(){ [ -f "$O/day-clear.png" ] || CROP=.70,.89,.64,.93 WHAT=plate-side-home PART=clear "$B" -t $T -b -P places.py -- "$O/day-clear.png" 1920 32; }
n(){ [ -f "$O/plate-side.png" ] || MODE=play WHAT=plate-side "$B" -t $T -b -P head.py -- "$O/plate-side.png" 1920 24; }
k(){ [ -f "$O/night-clear.png" ] || CROP=.70,.89,.64,.93 MODE=play WHAT=plate-side PART=clear "$B" -t $T -b -P head.py -- "$O/night-clear.png" 1920 32; }
s(){ [ -f "$O/sign.png" ] || "$B" -t $T -b -P sign.py -- "$O/sign.png" 1200 28; }
b(){ [ -f "$O/bounce-$1.png" ] || POSE=$1 "$B" -t $T -b -P bounce.py -- "$O/bounce-$1.png" 900 40; }
l(){ [ -f "$O/sign-line.png" ] || "$B" -t $T -b -P sign_line.py -- "$O/sign-line.png" 1600 28; }
y(){ [ -f "$O/cheer-$2.png" ] || WHO=$1 POSE=call-juno "$B" -t $T -b -P cast.py -- "$O/cheer-$2.png" 640 ${Q_:-20}; }
export -f c g p h n k s b l y
[ $# -gt 1 ] && { shift; printf '%s\n' "$@"; } | xargs -P ${P:-3} -I{} bash -c '{}' && exit
printf '%s\n' s "p plate-side-home court-side" h n k "c juno ready-juno" "c ruby ready-amara" "c amina ready-safiya" "c mei ready-mei" "c juno shot-juno" "c ruby shot-amara" "c amina shot-safiya" "c mei shot-mei" \
  "c ruby oops-amara" "c amina oops-safiya" "c mei oops-mei" "g juno oops" "g juno leap" "g juno spin" "b wait" "b cheer" l "y juno juno" "y ruby amara" "y amina safiya" "y mei mei" "g ruby leap" "g amina leap" "g mei leap" "g ruby spin" "g amina chest" "g mei spin" | xargs -P 3 -I{} bash -c '{}'
