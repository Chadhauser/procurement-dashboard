alter table tenders add column if not exists jurisdiction text default 'uk';
alter table tenders enable row level security; create policy t on tenders for select to authenticated using (is_dashboard_user()); grant select on tenders to authenticated;
create view v_cf with (security_invoker=on) as select id,source,notice_id,title,description,buyer_name,stage,cls_category,cls_category as category,value_min,value_max,(value_max is not null or value_min is not null) as value_known,deadline_date,published_date,source_url,'England'::text as nation,false as is_local,'public'::text as buyer_type,false as is_dps from tenders where source in ('contracts_finder','find_a_tender');
create view v_premarket with (security_invoker=on) as select id,source,notice_id,title,description,buyer_name,value_min,value_max,published_date,source_url,'England'::text nation,false is_local,'public'::text buyer_type,'services'::text main_category,''::text notice_type,deadline_date respond_by,''::text how_to_respond from tenders where stage='planning';
create view v_system_replacements with (security_invoker=on) as select *, null::text as region, null::text as system_kind from v_cf where false;
grant select on v_cf,v_premarket,v_system_replacements to authenticated,service_role;
grant usage on schema public to anon,authenticated,service_role; grant all on all tables in schema public to service_role;
