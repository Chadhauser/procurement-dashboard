set -e
pkill postgrest 2>/dev/null || true; B=/usr/lib/postgresql/16/bin; D=/tmp/brpg
[ -d $D ] && su postgres -c "$B/pg_ctl -D $D stop -m immediate" >/dev/null 2>&1 || true
rm -rf $D; mkdir $D; chown postgres $D
su postgres -c "$B/initdb -D $D -A trust >/dev/null && $B/pg_ctl -D $D -o '-p 5499 -k /tmp' -l /tmp/brpg.log -w start" >/dev/null
P="psql -h /tmp -p 5499 -U postgres -q -v ON_ERROR_STOP=1"; M=/home/claude/procurement-intel/supabase/migrations
$P -f schema.sql; $P -f $M/0001_init.sql; $P -f $M/0002_build_assessment.sql; $P -f $M/0007_bid_radar_tracking_and_push.sql; $P -c "alter table tenders add column if not exists jurisdiction text default 'uk'"; $P -f $M/0010_prime_targets.sql; $P -f after.sql
cat > /tmp/prst.conf <<C
db-uri = "postgres://authenticator:x@127.0.0.1:5499/postgres"
db-schemas = "public"
db-anon-role = "anon"
jwt-secret = "test-secret-that-is-at-least-32-characters"
db-max-rows = 1000
server-port = 5498
C
nohup pg/postgrest /tmp/prst.conf >/tmp/prst.log 2>&1 &
sleep 2; curl -s -o /dev/null -w "api %{http_code}\n" --noproxy '*' http://127.0.0.1:5498/pipeline
