#!/usr/bin/env python3
"""Write the 72-Hour Zero-Capital $500 Playbook to /output/entry.txt.

Deterministic, stdlib only. The playbook takes a solo developer with $0
upfront capital and an AI coding assistant to a first $500 in 72 hours,
paid on completion. Every step names the exact platform, buyer + pain,
deliverable, price, and outreach script.
"""

PLAYBOOK = (
    "72H $0->$500: solo dev + AI assistant, paid on completion.\n"
    "H0-4 UPWORK: search 'Shopify speed fix', filter Payment Verified. Buyer: Shopify "
    "owner losing sales, 5s+ load. Fix in 24h: compress images, remove dead apps. "
    "Price $150. Script: 'Hi [Name], your store loads in 6.1s - I'll cut it under "
    "2.5s in 24h, $150 paid on delivery. Free audit today?'\n"
    "H4-12 FIVERR: gig 'Fix your slow Shopify store in 24h, $150'. Buyer: owner "
    "searching Fiverr. Same 24h fix. Script (gig FAQ): 'Order now, send your store "
    "URL, fixed in 24h or refunded.'\n"
    "H12-48 DELIVER: AI runs PageSpeed, compresses images, removes dead apps; send "
    "before/after shots; escrow pays on delivery.\n"
    "H48-60 REDDIT r/shopify: post 'Fixed 2 stores this week, 2 free audits left.' "
    "Buyer: lurking owners. Same fix, rush. Price $200. DM: 'Your store loads 5.8s - "
    "$200, fixed in 24h, pay on delivery.'\n"
    "H60-72 CLOSE: PayPal invoice + report + review ask. "
    "Total $150+$150+$200=$500."
)


def main() -> None:
    import os

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAYBOOK)


if __name__ == "__main__":
    main()
