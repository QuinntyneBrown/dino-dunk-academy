#!/usr/bin/env bash
# The cute cast (round 3), two pictures at a time. It skips pictures that are already there.
#   B=<path to blender> bash cute.sh <output folder> <juno|ruby|amina|mei|trike|stella|rex|bounce> [pose ...]
set -u; export O=$1 WHO=$2 R2=1 CUTE=1 Q=${Q:-.75}; shift 2; mkdir -p "$O"
N=$(case $WHO in ruby) echo amara;; amina) echo safiya;; *) echo $WHO;; esac)
case $WHO in trike|stella) D="happy wait oops"; export F=dinos.py R=860;; rex) D=happy; export F=dinos.py R=860;; bounce) D="wait cheer"; export F=bounce.py R=900;;
 juno) D="leap spin ready-juno call-juno shot-juno oops"; export F=cast.py R=640;; *) D="leap $([ $WHO = amina ] && echo chest || echo spin) ready-$N call-juno shot-$N oops-$N"; export F=cast.py R=640;; esac
[ $# -gt 0 ] || set -- $D
draw(){ f="$O/$WHO-$1"; [ -f "$f.png" ] && return; if [ $1 = happy ]; then unset POSE; else export POSE=$1; fi; "$B" -t ${T:-4} -b -P $F -- "$f.png" $R ${SPP:-20} > "$f.log" 2>&1; [ -f "$f.png" ] && echo "$WHO $1 done" || { echo "$WHO $1 FAILED"; tail -3 "$f.log"; }; }
export -f draw; printf '%s\n' "$@" | xargs -P ${P:-2} -I{} bash -c 'draw {}'
