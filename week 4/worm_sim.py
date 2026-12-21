import random


def simulate(hosts=1000, vulnerable=0.5, attempts=3, steps=20, local=False, subnet=50, seed=1):
    rng = random.Random(seed)
    vuln = [rng.random() < vulnerable for _ in range(hosts)]
    infected = {i for i in range(hosts) if vuln[i]}
    infected = {rng.choice(sorted(infected))}
    history = [len(infected)]

    for _ in range(steps):
        new = set()
        for h in infected:
            for _ in range(attempts):
                if local and rng.random() < 0.7:
                    base = (h // subnet) * subnet
                    target = base + rng.randrange(subnet)
                else:
                    target = rng.randrange(hosts)
                if target < hosts and vuln[target]:
                    new.add(target)
        infected |= new
        history.append(len(infected))
    return history


if __name__ == "__main__":
    for label, kw in [("3 attempts", {}), ("6 attempts", {"attempts": 6}),
                      ("3 attempts, local", {"local": True})]:
        print(f"{label:20}", simulate(**kw))
