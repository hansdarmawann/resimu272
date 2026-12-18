# %% [markdown]
# # 1.0 Generate the 2027 Reset Calendar
#
# This notebook rebuilds, in pandas, the hourly 2027 reset calendar that
# originally lived in an Excel workbook. It then reconciles the pandas
# result against the workbook and saves the processed dataset. It is the
# technical appendix to notebook 2.0 (the HBS-style case).
#
# **Inputs:** `data/raw/2027_reset_simulations.xlsx`
#
# **Outputs:** `data/processed/reset_calendar_2027.csv`,
# `data/interim/xlsx_reconciliation.csv`

# %%
import numpy as np
import pandas as pd
from IPython.display import display

from reset_sim import config

# %% [markdown]
# ## Excel → pandas mapping
#
# | Col | Name | Excel formula | pandas equivalent |
# |---|---|---|---|
# | A | `n` | `=SEQUENCE(365*24,,0)` | `np.arange(8760)` |
# | B | `date_time` | `B2 = 2027-01-01 00:00; B3 = B2+(1/24)` | `pd.date_range("2027-01-01", periods=8760, freq="h")` |
# | C | `year` | `=TEXT($B2,"yyyy")` | `.dt.year` |
# | D | `month` | `=TEXT($B2,"mmmm")` | `.dt.month_name()` |
# | E | `name_of_day` | `=TEXT($B2,"dddd")` | `.dt.day_name()` |
# | F | `week_num` | `=WEEKNUM($B2)` (return_type 1) | `excel_weeknum()` |
# | G | `is_weekly_reset` | `=INT(MOD(A2,168)=0)` | `(n % 168 == 0).astype(int)` |
# | H | `is_hourly_reset` | `=INT(MOD(CEILING.MATH(24*(B2-$B$2)),5)=0)` | `(n % 5 == 0).astype(int)` |
# | I | `is_reset_period` | `=INT(OR(G2:H2))` | `(G \| H).astype(int)` |
#
# `is_hourly_reset` actually means the **5-hour (session) reset**. The
# column name is kept for traceability.

# %%
# Excel: =SEQUENCE(365*24,,0)
n = np.arange(config.HOURS_IN_YEAR)
calendar = pd.DataFrame({"n": n})
# Excel: B2 = 2027-01-01 00:00, B3 = B2 + (1/24)
calendar["date_time"] = pd.date_range(
    f"{config.YEAR}-01-01", periods=config.HOURS_IN_YEAR, freq="h"
)
# Excel: =TEXT($B2,"yyyy")
calendar["year"] = calendar["date_time"].dt.year
# Excel: =TEXT($B2,"mmmm")
calendar["month"] = calendar["date_time"].dt.month_name()
# Excel: =TEXT($B2,"dddd")
calendar["name_of_day"] = calendar["date_time"].dt.day_name()

# %%
def excel_weeknum(ts: pd.Series) -> pd.Series:
    """Replicate Excel WEEKNUM(date) with the default return_type 1.

    Weeks start on Sunday; the week containing 1 January is week 1.
    """
    jan1 = pd.to_datetime(ts.dt.year.astype(str) + "-01-01")
    sunday_based_offset = (jan1.dt.day_of_week + 1) % 7
    return (ts.dt.day_of_year - 1 + sunday_based_offset) // 7 + 1


# Excel: =WEEKNUM($B2)
calendar["week_num"] = excel_weeknum(calendar["date_time"])
# Excel: =INT(MOD(A2,168)=0), shifted by the anchor offset
weekly_shift = calendar["n"] - config.WEEKLY_ANCHOR_OFFSET_HOURS
calendar["is_weekly_reset"] = (
    (weekly_shift % config.WEEKLY_WINDOW_HOURS == 0) & (weekly_shift >= 0)
).astype(int)
# Excel: =INT(MOD(CEILING.MATH(24*(B2-$B$2)),5)=0)
calendar["is_hourly_reset"] = (
    calendar["n"] % config.SESSION_WINDOW_HOURS == 0
).astype(int)
# Excel: =INT(OR(G2:H2))
calendar["is_reset_period"] = (
    calendar["is_weekly_reset"] | calendar["is_hourly_reset"]
).astype(int)

# %%
# Derived columns, added after the nine original ones.
calendar["month_num"] = calendar["date_time"].dt.month
calendar["day_of_week_num"] = calendar["date_time"].dt.day_of_week
calendar["hour_of_day"] = calendar["date_time"].dt.hour
calendar["date"] = calendar["date_time"].dt.date
display(calendar.head(8))
display(calendar.tail(3))

# %% [markdown]
# ## Reconciliation with the Excel workbook
#
# All nine original columns are compared row by row against the workbook.
# `date_time` in the workbook is rounded to the second first, because it is
# built by repeatedly adding 1/24 and carries floating-point drift. Both
# sides are compared as strings.

# %%
xlsx = pd.read_excel(config.RAW_XLSX, engine="openpyxl")
xlsx["date_time"] = pd.to_datetime(xlsx["date_time"]).dt.round("s")
original_cols = list(xlsx.columns[:9])
display(xlsx.head(3))

# %%
parts = []
for col in original_cols:
    left = xlsx[col].astype(str).reset_index(drop=True)
    right = calendar[col].astype(str).reset_index(drop=True)
    bad = left != right
    parts.append(
        pd.DataFrame(
            {
                "n": calendar.loc[bad, "n"],
                "date_time": calendar.loc[bad, "date_time"],
                "column": col,
                "xlsx_value": left[bad],
                "pandas_value": right[bad],
            }
        )
    )
mismatch = pd.concat(parts, ignore_index=True)
display(mismatch.head())
display(mismatch.groupby("column").size().rename("mismatches").to_frame())
config.INTERIM_DATA_DIR.mkdir(parents=True, exist_ok=True)
mismatch.to_csv(config.RECONCILIATION_CSV, index=False)

# %%
# Acceptance checks (reference values from the research brief).
assert len(calendar) == 8760
assert calendar["date_time"].iloc[0] == pd.Timestamp("2027-01-01 00:00")
assert calendar["date_time"].iloc[-1] == pd.Timestamp("2027-12-31 23:00")
assert calendar["is_hourly_reset"].sum() == 1752
assert calendar["is_weekly_reset"].sum() == 53
assert calendar["is_reset_period"].sum() == 1794
both = (calendar["is_hourly_reset"] & calendar["is_weekly_reset"]).sum()
assert both == 11
feb = calendar.loc[calendar["month"] == "February", "is_hourly_reset"]
assert feb.sum() == 135
assert len(mismatch) == 52
assert (mismatch["column"] == "week_num").all()
flagged = calendar.set_index("n").loc[mismatch["n"]]
assert (flagged["name_of_day"] == "Sunday").all()
assert (flagged["hour_of_day"] == 0).all()
weekdays = calendar.loc[calendar["hour_of_day"] == 0, "day_of_week_num"] < 5
assert weekdays.sum() == 261
print("All reconciliation checks passed.")

# %% [markdown]
# ## Finding: floating-point drift in the workbook
#
# The workbook builds `date_time` by repeatedly adding `1/24`. Binary
# floating point cannot represent `1/24` exactly, so the error accumulates
# to about 1.8 milliseconds by year end.<sup>1</sup> `TEXT()` rounds, so
# day and month names look right, but `WEEKNUM()` truncates the serial
# number.<sup>2</sup> As a result every Sunday 00:00 row (52 rows) carries
# the previous week's number in `week_num`. The reset flags use the integer
# `n` and are unaffected. The pandas calendar uses exact timestamps and
# does not reproduce the defect.

# %%
config.PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
calendar.to_csv(
    config.CALENDAR_CSV, index=False, date_format="%Y-%m-%d %H:%M:%S"
)
display(pd.read_csv(config.CALENDAR_CSV).shape)

# %% [markdown]
# ## Summary
#
# - The pandas calendar has 8,760 hourly rows and reproduces every reset
#   flag in the workbook: 1,752 five-hour resets, 53 weekly resets, 1,794
#   hours with at least one reset, 11 hours with both.
# - The only disagreement is `week_num` on 52 Sunday 00:00 rows, caused by
#   floating-point drift in the workbook.
# - The processed calendar is saved for notebook 2.0.
#
# ### Endnotes
#
# 1. Microsoft, "Floating-Point Arithmetic May Give Inaccurate Results in
#    Excel," Microsoft Learn, accessed December 18, 2026,
#    https://learn.microsoft.com/en-us/office/troubleshoot/excel/floating-point-arithmetic-inaccurate-result.
# 2. Microsoft, "WEEKNUM Function," Microsoft Support, accessed December 18,
#    2026,
#    https://support.microsoft.com/en-us/office/weeknum-function-e5c43a03-b4ab-426c-b411-b18c13c75340.
