#!/bin/sh
# Runs all checks; exit code 0 only if all of them pass.  usage: PYTHON=python3 sh run_all.sh   (Python 3, no other packages; about half a minute)
cd "$(dirname "$0")" || exit 2
PY=${PYTHON:-python3}; mkdir -p logs; rc=0
for p in check_constants check_graphs; do "$PY" -O $p.py > logs/$p.log 2>&1; r=$?; cat logs/$p.log; echo "== $p.py : exit $r"; [ $r -eq 0 ] || rc=1; done
[ $rc -eq 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECK FAILED"
exit $rc
