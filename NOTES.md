What broke: min_years read the last number ("0-2 yrs" -> 2, not 0), so freshers were dropped.
normalize_city and dedupe compared case-sensitively and ignored aliases (Bangalore vs Bengaluru).
Changed: min_years uses the first number; city lookup is whitespace/case-insensitive;
dedupe key = lowercased company + title + normalized city (URL left out on purpose).
Added: search() in feed.py, GET /jobs in jobfeed/api.py (FastAPI), static index.html feed
(same cleaning logic re-implemented in JS, city filter + role search, newest first).
Threw away: keying dedupe on URL, because tracking params (?utm_source=) break the match.
Known call: dedupe runs before the fresher filter, so for 28 duplicate groups whose copies list
different experience, the first copy decides. Left as is; the issue defines duplicates by
company + title + city only.