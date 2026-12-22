"""
Draws burnup.png and burnup.csv from the git history. Run from the repo root:

    pip install matplotlib
    python docs/evidence/burnup.py

A story counts as written at the last commit on its branch, and as merged when
that branch went into develop. Points come from the backlog and sprint planning.
"""

import csv
import re
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = Path(__file__).parent
LONDON = ZoneInfo("Europe/London")

POINTS = {
    "FB-01": 3, "FB-02": 3, "FB-03": 2, "FB-04": 5, "FB-05": 3, "FB-06": 5, "FB-07": 3,
    "FB-08": 3, "FB-09": 3, "FB-10": 5, "FB-11": 3, "FB-12": 3, "FB-13": 2, "FB-14": 5,
    "FB-15": 2, "FB-16": 5, "FB-17": 3, "FB-18": 3, "FB-19": 5, "FB-20": 2, "FB-23": 3,
}  # fmt: skip

# FB-05 (layout) was only partly done in Sprint 1 and was finished by the UI refresh.
FINISHED_BY = {"FB-05": "FB-24"}

# FB-23 was added to the plan by this commit. Everything else was in the first backlog.
SCOPE_ADDED = ("FB-23", "a3d4196")


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def when(commit):
    return datetime.fromisoformat(git("log", "-1", "--format=%cI", commit)).astimezone(LONDON)


def story_dates():
    """The last merge into develop for each story branch, and the last commit on it."""
    dates = {}
    merges = git("log", "--first-parent", "--merges", "--reverse", "--format=%H %s", "develop")
    for line in merges.splitlines():
        commit, subject = line.split(" ", 1)
        match = re.search(r"feature/(FB-\d+)", subject)
        if match:
            dates[match[1]] = {"written": when(f"{commit}^2"), "merged": when(commit)}
    return dates


def running_total(rows, key):
    total, xs, ys = 0, [], []
    for row in sorted(rows, key=lambda row: row[key]):
        total += row["points"]
        xs.append(row[key])
        ys.append(total)
    return xs, ys


dates = story_dates()
rows = [
    {"story": story, "points": points, **dates[FINISHED_BY.get(story, story)]}
    for story, points in POINTS.items()
]

with open(HERE / "burnup.csv", "w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["story", "points", "written", "merged"])
    for row in rows:
        times = [f"{row[key]:%Y-%m-%d %H:%M}" for key in ("written", "merged")]
        writer.writerow([row["story"], row["points"], *times])

start = datetime(2026, 12, 21, 9, 0, tzinfo=LONDON)
end = datetime(2026, 12, 22, 20, 0, tzinfo=LONDON)
total = sum(POINTS.values())
story, commit = SCOPE_ADDED
added = when(commit)

installed = set(font_manager.get_font_names())
fonts = ["Arial", "Liberation Sans", "DejaVu Sans"]
plt.rcParams["font.family"] = [font for font in fonts if font in installed]
fig, ax = plt.subplots(figsize=(10, 5.8))
fig.subplots_adjust(left=0.07, right=0.97, top=0.82, bottom=0.2)

INK, MUTED = "#191919", "#666666"
scope = ([start, added, end], [total - POINTS[story], total, total])
ax.step(*scope, where="post", color=MUTED, lw=1.5, ls=(0, (6, 4)), label="Scope")

for key, colour, label in [
    ("written", "#f47230", "Written (last commit on the story branch)"),
    ("merged", "#257de0", "Merged into develop"),
]:
    xs, ys = running_total(rows, key)
    ax.step([start, *xs, end], [0, *ys, ys[-1]], where="post", color=colour, lw=2, label=label)

ax.annotate(
    f"{story} demo site added\nscope {total - POINTS[story]} to {total}",
    (added, total), xytext=(0, 8), textcoords="offset points", ha="center", color=INK, fontsize=9,
)  # fmt: skip

# Where each label sits next to its dot, so none of them cover a line.
RELEASES = {
    "v0.1.0": (28, -4), "v0.2.0": (7, -13), "v0.3.0": (7, -13), "v0.4.0": (7, -13),
    "v1.0.0": (-22, 9),
}  # fmt: skip

for name, offset in RELEASES.items():
    merge = git("log", "develop", "--merges", "-1", "--format=%H", f"--grep=release/{name}")
    done = sum(row["points"] for row in rows if row["merged"] <= when(merge))
    ax.plot(when(merge), done, "o", ms=8, color="#257de0", mec="white", mew=2, zorder=5)
    ax.annotate(
        f"{name}, {done}", (when(merge), done), xytext=offset,
        textcoords="offset points", color=INK, fontsize=9,
    )  # fmt: skip

ax.set_xlim(start, end)
# The date only goes under the first tick of each day.
day_one = mdates.date2num(start)
day_two = mdates.date2num(datetime(2026, 12, 22, tzinfo=LONDON))
ax.set_ylim(0, 85)
ax.set_ylabel("Story points", color=MUTED)
ax.xaxis.set_major_locator(mdates.HourLocator(byhour=(0, 6, 9, 12, 15, 18), tz=LONDON))
ax.xaxis.set_major_formatter(
    lambda x, _: f"{mdates.num2date(x, LONDON):%H:%M}"
    + (f"\n{mdates.num2date(x, LONDON):%a %d %b}" if x in (day_one, day_two) else "")
)
ax.grid(axis="y", color="#e6e6e6", lw=1)
ax.set_axisbelow(True)
ax.tick_params(colors=MUTED, length=0)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color("#cccccc")

fig.text(0.07, 0.94, "FoodBridge burnup, 21 to 22 December 2026", fontsize=15, weight="bold")
ax.legend(loc="lower left", bbox_to_anchor=(-0.01, 1.01), ncols=3, frameon=False, fontsize=9.5)
fig.text(
    0.07, 0.03,
    "Source: commit and merge times in the git history, drawn on 22 December 2026 after the work "
    "was done.\nStories were written first and merged one at a time, so the merged line shows "
    "integration, not coding speed.\nFB-24 and FB-25 were never estimated, so they add no points.",
    color=MUTED, fontsize=9, linespacing=1.4,
)  # fmt: skip

fig.savefig(HERE / "burnup.png", dpi=200)
