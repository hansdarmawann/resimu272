"""Project paths and simulation constants."""

from pathlib import Path

PROJ_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJ_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
INTERIM_DATA_DIR = DATA_DIR / "interim"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
REPORTS_DIR = PROJ_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

RAW_XLSX = RAW_DATA_DIR / "2027_reset_simulations.xlsx"
RECONCILIATION_CSV = INTERIM_DATA_DIR / "xlsx_reconciliation.csv"
CALENDAR_CSV = PROCESSED_DATA_DIR / "reset_calendar_2027.csv"

YEAR = 2027
HOURS_IN_YEAR = 365 * 24  # 2027 is not a leap year.
SESSION_WINDOW_HOURS = 5
WEEKLY_WINDOW_HOURS = 7 * 24
WEEKLY_ANCHOR_OFFSET_HOURS = 0  # 0 = Fri 2027-01-01 00:00, as in the xlsx.

WORKDAY_SESSION_START_HOURS = (9, 14)  # Mon-Fri 09:00-17:00 scenario.
MONTH_ORDER = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]
DAY_ORDER = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]
