import os
os.makedirs("/output", exist_ok=True)
text="AgentQuest grows when every daily check-in becomes a shareable passport stamp that unlocks quests with friends, not just points for one wallet."
assert 1 <= len(text) <= 240
open("/output/entry.txt","w",encoding="utf-8").write(text)
