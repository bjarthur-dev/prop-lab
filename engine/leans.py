"""Playbook v2 rule 4 as code. adjust(p_over, sport, stat, line, ctx) -> lean-adjusted p_over.
ctx keys (optional): team_fav (+ = player's team favored by X pts), share_trend (last2 - prior4 usage share),
teammate_out (bool, NBA: a >=28-min teammate out). Keep in sync with System/Boost Playbook.md rule 4."""
def adjust(p_over,sport,stat,line,ctx=None):
    c=ctx or {}; u=0.0   # u = amount added to the UNDER (negative = toward over)
    dog=c.get('team_fav') is not None and c['team_fav']<=-3.5 and c.get('pos')!='QB'  # underdog effect was measured on RBs only; trailing QBs scramble MORE
    if sport=='NFL':
        if stat=='rush_att': u+=.04+(.04 if dog else 0)
        elif stat=='rush_yds': u+=(.03 if line<50 else 0)+(.04 if dog else 0)
        elif stat=='rec': u+=.02 if line>=3.5 else 0
        elif stat=='pass_yds': u-=0 if dog else .02
        st=c.get('share_trend')
        if st is not None:
            if stat=='rec_yds' and st<=-.05: u-=.05
            if stat=='rush_yds' and st>=.05: u-=.02
    elif sport=='NBA':
        out=c.get('teammate_out',False)
        if stat=='points': u+=(-.02 if out else (.02 if line>=20 else .01))
        elif stat=='pra': u+=(-.02 if out else .01)
        elif stat=='rebounds': u+=.005 if line<=6.5 else (-.02 if line>=9.5 else 0)
    return min(max(p_over-u,.01),.99)
