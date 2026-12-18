cd /home/claude/kay
for n in "$@"; do python3 paket.py p$n.txt Kayseri p$n.json; cp p$n.json /home/claude/kesif/spor/kay-$n.json; done
cd /home/claude/kesif && git add spor && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Kayseri spor $*. parça" ; git -c push.negotiate=true push -q origin HEAD 2>&1 | grep -v remote; H=$(git rev-parse HEAD); echo $H; for n in "$@"; do curl -s https://raw.githubusercontent.com/albayrak21/kesif/$H/spor/kay-$n.json | sha256sum; done
