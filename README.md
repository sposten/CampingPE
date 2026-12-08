# CampingPE — The "Pro Enough" Guide to Camping & Backpacking

A friendly, practical, zero-gatekeeping guide to getting comfortable outdoors, from a first car-camping weekend to a first multi-night backpacking trip, for students, young adults and families.

## Files in This Repository

- **[`pro-enough-camping-backpacking-guide.md`](pro-enough-camping-backpacking-guide.md)** — Full Markdown source (with Mermaid diagrams, tables, and exercises).
- **[`pro-enough-camping-backpacking-guide.html`](pro-enough-camping-backpacking-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-camping-backpacking-guide.pdf`](pro-enough-camping-backpacking-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them.

## What's Inside

1. **Part 1: Getting Outside** — Why camp (and a 90-second history), the kinds of camping (car, front-country, backpacking, paddle, hammock, winter), public lands, reservations, permits and dispersed camping, planning a trip within your ability (weather, group size, trip plans, calling for help), and the Ten Essentials.
2. **Part 2: Gear That Works (Without Going Broke)** — Tents, tarps and hammocks; the sleep system (pad R-values and ASTM F3340, ISO 23537 sleeping-bag ratings); layering and why cotton fails when wet; footwear and blisters; pack fit, loading and base weight; borrowing, renting and buying used; stoves, fuel, carbon monoxide, food and dishes; water treatment with CDC numbers.
3. **Part 3: Camp Skills** — Campsite selection, campfires and "dead out," food storage and wildlife (canisters, lockers, hangs, bear spray), Leave No Trace's Seven Principles in plain English, catholes and WAG bags, five useful knots and a tarp pitch, hiking pace (Naismith's rule), and weather and lightning.
4. **Part 4: Priya and Jordan's First Overnight** — A running scenario in eight sections: a backyard and car-camping shakedown, planning a two-night loop, gearing up on a budget, packing and weighing, hiking in and setting camp, the camp kitchen and food storage, a rainy night, and packing out with no trace.
5. **Part 5: Real-World Camping** — Camping with kids and dogs, trail manners and right of way, cleaning and storing gear, and "The trip is going sideways": a troubleshooting playbook for rain, cold nights, stoves, blisters, running late and a struggling group member.
6. **Appendix A:** The "Pro Enough" Camping & Backpacking Cheat Sheet (Ten Essentials, numbers worth remembering, before-you-go and at-camp checklists).
7. **Appendix B:** A–Z Glossary.
8. **Appendix C:** Where to Learn More (agencies, courses and organizations, books, skills sites, and sibling guides).

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-camping-backpacking-guide.md
```

Regenerate the figures with `python3 figures/make_figures.py` (no dependencies).

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-camping-backpacking-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
