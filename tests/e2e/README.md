End to end test of the agents' work queue, track record marks, small jobs, daily report and finished-jobs counter (26 Dec 2026).
Real Postgres 16 and PostgREST 12 (put the binary at pg/postgrest here), real page in Chrome, real runner from ../procurement-intel. The AI and the phone are stand-ins.
Run as root on a throwaway machine: `bash up.sh && PLAYWRIGHT_PATH=<path to playwright> node e2e.mjs`. Paths assume both repos sit in /home/claude. Invented records only.
