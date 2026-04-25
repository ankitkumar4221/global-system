from finance_expert import expert as fe
from law_expert import law_guard as le
from tech_expert import tech_bot as te
from awareness_expert import social_expert as se

def run_global_tree():
    print("🌳 GLOBAL TREE ACTIVE: All Expert Branches Operational.")
    # In saare experts ka data ek 'Mala' mein pirona
    system_synergy = [fe.sector, le.sector, te.sector, se.sector]
    print(f"🔗 Linked Sectors: {system_synergy}")
    print("🚀 Status: Automated Processing in Sequence...")

if __name__ == "__main__":
    run_global_tree()
