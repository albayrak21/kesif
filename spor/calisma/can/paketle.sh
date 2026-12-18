cd /home/claude/can
for n in "$@"; do python3 paket.py p$n.txt Çanakkale p$n.json; cp p$n.json /home/claude/kesif/spor/can-$n.json; done
cd /home/claude/kesif && git add spor && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Çanakkale spor $*. parça" ; git -c push.negotiate=true push -q origin HEAD 2>&1 | grep -v remote; H=$(git rev-parse HEAD); echo $H; for n in "$@"; do curl -s https://raw.githubusercontent.com/albayrak21/kesif/$H/spor/can-$n.json | sha256sum; done
