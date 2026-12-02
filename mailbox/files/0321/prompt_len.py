import sys
sys.path.insert(0, ".")
import agent_core as ac, pocket_conquest as pc
import proof_techs as pt
pos = pc.initial_position()
p0 = ac.build_prompt(pos, pc.legal_moves(pos))
print("initial-position prompt:", len(p0), "chars")
rp = pt.rich_position()
pr = ac.build_prompt(rp, pc.legal_moves(rp))
print("widest proof scenario (proof_techs.rich_position) prompt:", len(pr), "chars")
print("cap 4000 ->", "OK" if max(len(p0), len(pr)) <= 4000 else "OVER")
