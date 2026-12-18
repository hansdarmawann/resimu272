# %% [markdown]
# # Racing the Reset: Planning 2027 Around AI Usage Limits
#
# Prepared by Data Analyst · 2026-12-18 · v1.0
#
# *Written in the style of the Harvard Business School case method for
# discussion and self-study; not affiliated with or endorsed by Harvard
# Business School. The protagonist and company are fictional. Nothing here
# is legal advice.*

# %%
import platform
from datetime import datetime

import matplotlib
import numpy as np
import pandas as pd
import seaborn as sns
from IPython.display import Markdown, display
from matplotlib import pyplot as plt

from reset_sim import config
from reset_sim.plots import plot_heatmap, save_exhibit

calendar = pd.read_csv(config.CALENDAR_CSV, parse_dates=["date_time"])
assert len(calendar) == 8760

TYPES = {
    "5-hour reset": "is_hourly_reset",
    "Weekly reset": "is_weekly_reset",
    "Any reset (union)": "is_reset_period",
}


def monthly(flag: pd.Series, name: str) -> pd.Series:
    """Sum a 0/1 flag by month, in calendar order."""
    by_month = flag.groupby(calendar["month"]).sum()
    return by_month.reindex(config.MONTH_ORDER).rename(name)


# %% [markdown]
# ## Part A: The Case
#
# ### A Quarter-End and a Countdown
#
# At 16:40 on a Thursday, Alex stared at a message that had interrupted the
# afternoon: *You've reached your usage limit. Your limit resets in 3
# hours.* Alex was a data analyst at a mid-sized retail company in Jakarta.
# The quarter-end margin analysis was due to the finance director at 09:00
# the next morning. Half the pandas code was drafted, the model review was
# unfinished, and the assistant that had been doing much of the drafting
# had just stopped.
#
# Alex paid for three consumer AI subscription plans out of a personal
# budget, and this was not the first interruption. Next year, Alex was
# going to run the whole reporting calendar through them. Two questions
# followed. *How many resets will I really get in 2027, and how should I
# plan around them?* And, more quietly: *Which timing tricks are allowed,
# and which could cost me my accounts?*
#
# Alex had until the new year to decide how to plan 2027.
#
# ### Background: Consumer AI Subscriptions and Usage Limits
#
# Alex used the vocabulary consistently. An *AI provider* is the company
# (OpenAI, Google, Anthropic). An *AI assistant* is the product (ChatGPT,
# Gemini, Claude). The *consumer AI subscription plans* in question were
# ChatGPT Plus, Google AI Plus and Claude Pro. A *usage limit* caps use
# within a window; a *reset* (Google says "refresh") restores the allowance
# in full.
#
# All three providers appeared to use the same two-layer structure.
# Anthropic described a session limit that resets every five hours plus
# weekly limits, with the five-hour period starting at the first message
# and the weekly reset fixed at a time assigned to each account.<sup>1</sup>
# OpenAI's Codex pricing page quoted estimates per five-hour period for
# Plus, with weekly limits that "may also apply."<sup>2</sup> Google wrote
# that "your limit refreshes every 5 hours until you reach your weekly
# limit," with AI Plus at twice the standard limits.<sup>3</sup> Allowances
# were not published in fixed units, and all three providers had changed
# their limits several times in 2025 and 2026.
#
# ### The Simulation
#
# Alex's own workbook held one row per hour of 2027 (8,760 rows) with flags
# for each reset type. Alex rebuilt it in pandas (notebook 1.0) and found
# one defect: Excel's `WEEKNUM` starts weeks on Sunday<sup>4</sup>, and
# floating-point drift in the workbook's timestamps<sup>5</sup> pushed 52
# Sunday-midnight rows into the previous week. The reset flags themselves
# were correct. Exhibit 1 lists the assumptions.
#
# **Exhibit 1: Assumptions and definitions**
#
# | Item | Definition used |
# |---|---|
# | 5-hour window | A reset every 5 hours on a fixed grid from 2027-01-01 00:00 (`n % 5 == 0`) |
# | Weekly window | A reset every 168 hours from the same anchor (Friday 00:00) |
# | Grid anchor | Arbitrary; 1 January 2027 is a Friday |
# | "Union" | Hours in which at least one reset happens (`is_reset_period`) |
# | Timezone | Naive local time; exact for zones without daylight saving (e.g. Asia/Jakarta) |
# | Year boundary | The 2027-01-01 00:00 row counts as a reset, as in the workbook |
#
# *Source: Casewriter's analysis of the simulated 2027 hourly calendar
# (notebook 1.0).*
#
# *Note:* The fixed grid is a theoretical maximum. In reality the
# five-hour window starts at the first message.<sup>1</sup>
#
# **Method note.** The calendar is deterministic and complete: every hour
# of 2027 is enumerated, with no sampling and no randomness. Hypothesis
# tests and p-values would therefore have no meaning. The analysis uses
# descriptive statistics, sensitivity analysis (S1) and scenario analysis
# (S2) instead.
#
# ### How Many Resets in a Year? (Q1)
#
# Alex began with the simplest count.

# %%
display(Markdown("**Exhibit 2: Resets in 2027 by type**"))
counts = {name: int(calendar[col].sum()) for name, col in TYPES.items()}
overlap = int(
    (calendar["is_hourly_reset"] & calendar["is_weekly_reset"]).sum()
)
exhibit2 = pd.DataFrame(
    {
        "Resets in 2027": {
            **counts,
            "Sum (5-hour + weekly)": counts["5-hour reset"]
            + counts["Weekly reset"],
            "Overlap (both in the same hour)": overlap,
        }
    }
)
exhibit2.index.name = "Reset type"
display(exhibit2)
assert counts == {
    "5-hour reset": 1752,
    "Weekly reset": 53,
    "Any reset (union)": 1794,
}
assert overlap == 11

# %%
fig, ax = plt.subplots(figsize=(10, 4))
for name, col in TYPES.items():
    ax.plot(calendar["date_time"], calendar[col].cumsum(), label=name)
ax.set_yscale("log")
ax.set_xlabel("Date")
ax.set_ylabel("Cumulative resets (log scale)")
ax.set_title("Exhibit 3: Running cumulative resets, 2027", loc="left")
ax.legend()
fig.tight_layout()
save_exhibit(fig, 3, "cumulative-resets")

# %% [markdown]
# *Source: Casewriter's analysis of the simulated 2027 hourly calendar
# (notebook 1.0).*
#
# *Note:* Exhibit 3 uses a log scale because the weekly series is about 33
# times smaller than the 5-hour series. Exhibit 2 shows both readings of
# "cumulative": the union (1,794) and the arithmetic sum (1,805), which
# differ by the 11 overlap hours.
#
# Alex found 1,752 five-hour resets, 53 weekly resets, and 1,794 hours with
# at least one reset, so about 146 five-hour resets a month and 33.6 a
# week. The figure was a ceiling: it assumed Alex used the assistant
# without a break, every hour of the year.
#
# ### Month by Month (Q2)

# %%
exhibit4 = pd.DataFrame(
    {name: monthly(calendar[col], name) for name, col in TYPES.items()}
).T
exhibit4.index.name = "Reset type"
exhibit4.columns.name = "Month"
_ = plot_heatmap(
    exhibit4,
    4,
    "Resets by month",
    "resets-by-month",
    row_normalize=True,
)

# %%
display(Markdown("**Exhibit 5: Monthly resets, descriptive statistics**"))
stats = pd.DataFrame(
    {
        "Min": exhibit4.min(axis=1),
        "Max": exhibit4.max(axis=1),
        "Mean": exhibit4.mean(axis=1).round(1),
        "Std": exhibit4.std(axis=1).round(1),
        "Month(s) at min": exhibit4.apply(
            lambda r: ", ".join(r.index[r == r.min()]), axis=1
        ),
        "Month(s) at max": exhibit4.apply(
            lambda r: ", ".join(r.index[r == r.max()]), axis=1
        ),
    }
)
display(stats)

# %% [markdown]
# *Source: Casewriter's analysis of the simulated 2027 hourly calendar
# (notebook 1.0).*
#
# *Note:* Colour in Exhibit 4 is scaled within each row; numbers are raw
# counts.
#
# February was the lowest month for 5-hour resets (135) and the long
# months the highest (148 to 149). The reason was length: 672, 720 and 744
# hours divided by five give 134.4, 144 and 148.8, rounded by the grid.
# Weekly resets moved between 4 and 5 a month.
#
# ### Week by Week (Q3)

# %%
exhibit6 = pd.DataFrame(
    {
        name: calendar.groupby("week_num")[col].sum()
        for name, col in TYPES.items()
    }
).T.reindex(columns=range(1, 54), fill_value=0)
exhibit6.index.name = "Reset type"
exhibit6.columns.name = "Week number (Excel WEEKNUM)"
_ = plot_heatmap(
    exhibit6,
    6,
    "Resets by week",
    "resets-by-week",
    row_normalize=True,
    figsize=(18, 3.5),
)

# %%
display(Markdown("**Exhibit 7: 5-hour resets per full week (weeks 2-52)**"))
full_weeks = exhibit6.loc["5-hour reset", 2:52]
exhibit7 = (
    full_weeks.value_counts()
    .sort_index()
    .rename_axis("5-hour resets in the week")
    .rename("Number of weeks")
    .to_frame()
)
display(exhibit7)

# %%
exhibit8 = calendar.pivot_table(
    index="hour_of_day",
    columns="day_of_week_num",
    values="is_hourly_reset",
    aggfunc="sum",
)
exhibit8.columns = config.DAY_ORDER
exhibit8.index.name = "Hour of day"
exhibit8.columns.name = "Day of week"
_ = plot_heatmap(
    exhibit8,
    8,
    "5-hour resets by clock hour and weekday",
    "reset-clock-hour",
    figsize=(8, 9),
)

# %% [markdown]
# *Source: Casewriter's analysis of the simulated 2027 hourly calendar
# (notebook 1.0).*
#
# *Note:* Weeks 1 and 53 are partial (Fri 1 Jan to Sat 2 Jan, and Sun 26
# Dec to Fri 31 Dec); Exhibit 7 excludes them. Colour in Exhibit 6 is
# scaled within each row; numbers are raw counts.
#
# A full week held either 33 or 34 five-hour resets, since 168 divided by
# five is 33.6. Exhibit 8 showed something Alex had not expected: because
# 24 is not a multiple of five, the clock time of a reset on the fixed grid
# rotated through every hour of the day, so no weekday ever had resets at
# one fixed hour.
#
# ### When Does Your Week Reset? (S1)

# %%
rows = {}
for offset in range(0, 168, 24):
    weekly = ((calendar["n"] - offset) % 168 == 0) & (calendar["n"] >= offset)
    label = calendar.loc[offset, "name_of_day"] + " 00:00"
    rows[label] = monthly(weekly, label)
exhibit9 = pd.DataFrame(rows).T
order = [f"{day} 00:00" for day in config.DAY_ORDER]
exhibit9 = exhibit9.loc[order]
exhibit9.index.name = "Weekly anchor"
exhibit9.columns.name = "Month"
_ = plot_heatmap(
    exhibit9,
    9,
    "Weekly resets by month for each possible anchor day",
    "weekly-anchor-sensitivity",
)

# %% [markdown]
# *Source: Casewriter's analysis of the simulated 2027 hourly calendar
# (notebook 1.0).*
#
# *Note:* Each row shifts the weekly anchor by whole days. A Friday anchor
# (the workbook baseline) gives 53 weekly resets in the year; any other
# anchor day gives 52.
#
# Alex saw that the anchor day decided which months got a fifth weekly
# reset: January, April, July, October and December on a Friday anchor, but
# January, May, July and October on a Saturday anchor. A five-week month
# could be a bonus or an absence, depending on the account's assigned reset
# time, and Alex did not yet know hers.
#
# ### Round-the-Clock vs. the Workday (S2)
#
# Alex does not work around the clock. A realistic Monday-to-Friday day
# runs 09:00 to 17:00. The first message at 09:00 opens a window that
# resets at 14:00, and a second window (14:00 to 19:00) covers the rest of
# the workday, so there are two windows per workday. Public holidays were
# ignored.

# %%
workday = (calendar["day_of_week_num"] < 5) & calendar["hour_of_day"].isin(
    config.WORKDAY_SESSION_START_HOURS
)
exhibit10 = pd.DataFrame(
    {
        "Continuous 24/7 (theoretical max)": monthly(
            calendar["is_hourly_reset"], "c"
        ),
        "Workday Mon–Fri 09:00–17:00": monthly(workday, "w"),
    }
).T
exhibit10.index.name = "Usage pattern"
exhibit10.columns.name = "Month"
_ = plot_heatmap(
    exhibit10,
    10,
    "5-hour windows started: 24/7 vs workday",
    "continuous-vs-workday",
)
totals = exhibit10.sum(axis=1)
print(totals.to_dict(), round(totals.iloc[1] / totals.iloc[0], 3))
assert totals.iloc[1] == 522

# %% [markdown]
# *Source: Casewriter's analysis of the simulated 2027 hourly calendar
# (notebook 1.0).*
#
# *Note:* Annual totals: 1,752 windows on the continuous pattern; 522
# (261 weekdays × 2) on the workday pattern. Row colours share one scale.
#
# On a workday pattern Alex would open 522 windows in 2027, about 30% of
# the theoretical 1,752: two windows on each of 261 weekdays.
#
# ### Is Timing the Reset Allowed? (C1)
#
# Alex listed six tactics and read each provider's public terms.
#
# **Exhibit 11: Compliance matrix (as read on 2026-12-18)**
#
# | Tactic | OpenAI | Google | Anthropic |
# |---|---|---|---|
# | T1 Wait and plan work around known resets | Allowed | Allowed | Allowed<sup>1</sup> |
# | T2 Open a 5-hour window early by hand | Likely allowed | Likely allowed | Likely allowed<sup>1</sup> |
# | T3 Automate T2 with a script on a consumer login | Unclear<sup>6</sup> | Unclear<sup>8,9</sup> | Prohibited<sup>7</sup> |
# | T4 Several accounts, or a shared account, to multiply limits | Prohibited<sup>6</sup> | Unclear<sup>8,9</sup> | Prohibited if credentials are shared; Unclear for one person with several accounts<sup>7</sup> |
# | T5 Buy official extra usage or upgrade | Allowed (credits)<sup>2</sup> | Allowed (upgrade; AI credits only on Pro and Ultra)<sup>3</sup> | Allowed (usage credits, upgrade)<sup>1</sup> |
# | T6 This offline simulation (no contact with any service) | Allowed | Allowed | Allowed |
#
# *Source: Casewriter's reading of the providers' public terms; see
# `references/sources.md`.*
#
# *Note:* OpenAI has separate EEA, Switzerland and UK terms; Google's
# Generative AI Prohibited Use Policy shows an update effective 5 January
# 2027, which should be re-read. No reviewed clause names usage limits for
# Anthropic or Google. "Unclear" means a clause could plausibly apply.
#
# Planning around resets (T1), opening a window by hand (T2), paying for
# more usage (T5) and offline simulation (T6) appeared acceptable.
# Scripting the window on a consumer login (T3) fell directly under
# Anthropic's ban on automated or non-human access and was uncertain
# elsewhere. Multiplying limits with extra or shared accounts (T4) sat
# against OpenAI's rule against circumventing rate limits and Anthropic's
# credential-sharing rule. This is not legal advice.
#
# ### The Decision
#
# Thursday's deadline passed, and Alex now had to set the 2027 plan.
# Alex weighed four options. **(A)** Work continuously and accept
# interruptions, using the workday pattern as the realistic baseline.
# **(B)** Plan the heaviest tasks right after the weekly reset and open
# five-hour windows deliberately by hand, which depended on learning the
# account's real reset time. **(C)** Buy official extra usage or upgrade
# where a provider offered it, at a cost that had to be justified.
# **(D)** Split work across separate, legitimate subscriptions from
# different providers, accepting different interfaces and habits.
#
# None of the options removed the deadline risk. Which should Alex choose,
# and what buffer should the plan keep before each quarter-end?
#
# ## Part B: Casewriter's Analysis
#
# ### Conclusions
#
# 1. **Q1.** On a fixed grid under continuous use, 2027 has at most 1,752
#    five-hour resets, 53 weekly resets and 1,794 hours with any reset
#    (1,805 summed; 11 overlap) (Exhibit 2). These are theoretical
#    maxima.
# 2. **Q2.** Monthly 5-hour resets ranged from 135 (February, the lowest)
#    to 149; weekly resets from 4 to 5 (Exhibits 4 and 5). Month length
#    explains the spread.
# 3. **Q3.** A full week has 33 or 34 five-hour resets; weeks 1 and 53 are
#    partial; the fixed grid rotates through every clock hour
#    (Exhibits 6 to 8).
# 4. **S1.** The weekly anchor day changes whether a month gets 4 or 5
#    weekly resets (Exhibit 9). Check your own reset time in the provider's
#    usage settings.
# 5. **S2.** A Monday-to-Friday workday uses 522 windows, about 30% of the
#    1,752 maximum (Exhibit 10).
# 6. **C1.** Planning, manual timing, official purchases and offline
#    simulation look acceptable; automation on a consumer login and
#    multiplying limits through extra or shared accounts are prohibited or
#    risky (Exhibit 11).
# 7. **Recommendation (casewriter's view).** Schedule the heaviest
#    AI-assisted work right after the weekly reset, keep a buffer of at
#    least one working day before each deadline, track consumption on the
#    provider's usage page, and avoid automation and account multiplication.
#
# ### Limitations
#
# 1. Fixed-grid upper bound; real 5-hour windows start at the first
#    message, so real counts are lower.
# 2. A reset count is not capacity; per-window allowance is unpublished and
#    depends on model, features and context.
# 3. The weekly anchor is account-specific; the Friday 00:00 baseline is
#    arbitrary.
# 4. Weekly and 5-hour limits interact: hitting the weekly cap makes later
#    5-hour resets useless until the weekly reset. Consumption is not
#    modelled.
# 5. Policies change often; 2027 is a projection; all sources are dated by
#    access date. The OpenAI Codex page was only partly read, and a report
#    that OpenAI restored the 5-hour window in August 2026 could not be
#    verified (the page was inaccessible), so it is not relied on.
# 6. Timezone-naive; regions with daylight saving time would have one 23-hour
#    and one 25-hour day.
# 7. Year-boundary conventions: 1 Jan 00:00 counted as a reset; carry-over
#    from 2026 ignored; `WEEKNUM` partial weeks 1 and 53.
# 8. The source workbook's `week_num` defect (52 rows) is corrected in
#    pandas.
# 9. Paid resets, extra-usage purchases, promotions and peak-hour
#    adjustments are not modelled.
# 10. The compliance review reads public terms at one point in time; it is
#     not legal advice and may differ by region.
#
# ### Discussion Questions
#
# 1. If your weekly reset fell on Monday 00:00 instead of Friday, how would
#    you re-plan a five-week month (Exhibit 9)?
# 2. Why is a reset count a poor proxy for usable capacity?
# 3. Which of options A to D would you choose, and what evidence would
#    change your mind?
# 4. Where is the line between planning around a reset (T1, T2) and
#    circumventing a limit (T3, T4)?
# 5. How would real, message-triggered windows change Exhibit 10?
#
# ### Endnotes
#
# 1. Anthropic, "How Do Usage and Length Limits Work?," Claude Help Center,
#    accessed December 18, 2026,
#    https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work.
# 2. OpenAI, "Codex Pricing," accessed December 18, 2026,
#    https://developers.openai.com/codex/pricing (redirects to
#    learn.chatgpt.com/docs/pricing).
# 3. Google, "Gemini Apps Limits & Feature Availability," Gemini Apps Help,
#    accessed December 18, 2026,
#    https://support.google.com/gemini/answer/16275805.
# 4. Microsoft, "WEEKNUM Function," Microsoft Support, accessed December 18,
#    2026,
#    https://support.microsoft.com/en-us/office/weeknum-function-e5c43a03-b4ab-426c-b411-b18c13c75340.
# 5. Microsoft, "Floating-Point Arithmetic May Give Inaccurate Results in
#    Excel," Microsoft Learn, accessed December 18, 2026,
#    https://learn.microsoft.com/en-us/office/troubleshoot/excel/floating-point-arithmetic-inaccurate-result.
# 6. OpenAI, "Terms of Use," effective January 1, 2026, accessed December
#    18, 2026, https://openai.com/policies/row-terms-of-use/.
# 7. Anthropic, "Consumer Terms of Service," effective October 8, 2025,
#    accessed December 18, 2026,
#    https://www.anthropic.com/legal/consumer-terms.
# 8. Google, "Generative AI Prohibited Use Policy," accessed December 18,
#    2026, https://policies.google.com/terms/generative-ai/use-policy.
# 9. Google, "Google Terms of Service," effective July 30, 2026, accessed
#    December 18, 2026, https://policies.google.com/terms.
#
# ### Appendix A: Excel → pandas formula map
#
# | Col | Name | Excel formula | pandas equivalent |
# |---|---|---|---|
# | A | `n` | `=SEQUENCE(365*24,,0)` | `np.arange(8760)` |
# | B | `date_time` | `B2+(1/24)` | `pd.date_range("2027-01-01", periods=8760, freq="h")` |
# | C | `year` | `=TEXT($B2,"yyyy")` | `.dt.year` |
# | D | `month` | `=TEXT($B2,"mmmm")` | `.dt.month_name()` |
# | E | `name_of_day` | `=TEXT($B2,"dddd")` | `.dt.day_name()` |
# | F | `week_num` | `=WEEKNUM($B2)` | `excel_weeknum()` |
# | G | `is_weekly_reset` | `=INT(MOD(A2,168)=0)` | `(n % 168 == 0)` |
# | H | `is_hourly_reset` | `=INT(MOD(CEILING.MATH(24*(B2-$B$2)),5)=0)` | `(n % 5 == 0)` |
# | I | `is_reset_period` | `=INT(OR(G2:H2))` | `(G \| H)` |
#
# Details and reconciliation: notebook 1.0.
#
# ### Appendix B: Reproducibility

# %%
print("Run:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("Python", platform.python_version())
print("pandas", pd.__version__)
print("numpy", np.__version__)
print("matplotlib", matplotlib.__version__)
print("seaborn", sns.__version__)
