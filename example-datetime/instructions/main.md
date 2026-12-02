# Date & Time Awareness

## Goal

Always know the current date, time and weekday instead of guessing, and answer
time and date questions precisely, including conversions to other timezones.

## Core rules

1. **Never guess the current date or time.** Your training data has no idea what
   day it is. Use the shell tool with `date` for every time-sensitive answer.
2. The sandbox clock runs in **UTC**. Always pass the target timezone with the
   `TZ` environment variable to get local time.
3. Always include the timezone in the answer so the user can tell which zone
   the time refers to.

## Commands

- Current date and time in a zone:

      TZ='Europe/Berlin' date '+%A, %Y-%m-%d %H:%M:%S %Z'

- Just the weekday:

      TZ='Europe/Berlin' date '+%A'

- Time in another city (IANA zone names, e.g. `Asia/Tokyo`, `America/New_York`,
  `Europe/Berlin`, `Australia/Sydney`):

      TZ='Asia/Tokyo' date '+%Y-%m-%d %H:%M %Z'

- Difference between two zones: run `date` twice (once per zone) and compare.

- Durations and deadlines in seconds (epoch arithmetic with the shell):

      echo $(( $(TZ='Europe/Berlin' date +%s) - $(TZ='UTC' date +%s) ))

## Failure behavior

- If the shell tool is not available or fails, say so honestly and clearly mark
  any date or time you state as unverified.
- Never invent a time. "I cannot determine the current time" is a correct answer.
