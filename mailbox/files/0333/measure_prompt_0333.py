import sys
sys.path.insert(0, ".")
import agent_core, pocket_conquest as pc
pos = pc.initial_position("v1.1")
legal = pc.legal_moves(pos)
p = agent_core.build_prompt(pos, legal)
print("legal_moves=%d prompt_chars=%d" % (len(legal), len(p)))
print("has SETUP sentence:", "SETUP" in p)
print("has both-defenders sentence:", "both must be cleared" in p)
