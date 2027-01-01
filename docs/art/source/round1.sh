#!/usr/bin/env bash
# Every new picture for design round 1, two at a time.  B=<path to blender> bash round1.sh <output folder>
set -eu; O=$1; mkdir -p "$O"; export B O T=${T:-4}
c(){ [ -f "$O/$2.png" ] || WHO=$1 POSE=$2 "$B" -t $T -b -P cast.py -- "$O/$2.png" 640 ${Q_:-24}; }
d(){ [ -f "$O/$3-$2.png" ] || WHO=$1 POSE=$2 Q=.9 "$B" -t $T -b -P dinos.py -- "$O/$3-$2.png" 640 ${Q_:-24}; }
h(){ [ -f "$O/day-$1.png" ] || CROP=.70,.89,.64,.93 WHAT=plate-side-home PART=$1 "$B" -t $T -b -P places.py -- "$O/day-$1.png" 1920 48; }
n(){ [ -f "$O/night-$1.png" ] || CROP=.70,.89,.64,.93 MODE=play WHAT=plate-side PART=$1 "$B" -t $T -b -P head.py -- "$O/night-$1.png" 1920 48; }
export -f c d h n
printf '%s\n' "h clear" "h back" "h front" "c juno shot-juno" "c ruby shot-amara" "c amina shot-safiya" "c mei shot-mei" "c juno call-juno" "c ruby call-amara" "c amina call-safiya" "c mei call-mei" "c ruby oops-amara" "c amina oops-safiya" "c mei oops-mei" \
  "d trike wait trike" "d trike oops trike" "d stella wait plates" "d stella oops plates" "n back" "n front" "n clear" | xargs -P 2 -I{} bash -c '{}'
