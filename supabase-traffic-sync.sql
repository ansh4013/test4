-- Nexora cross-device sync: traffic events + owner state
-- Run once in the Supabase SQL editor.

create table if not exists public.analytics_events (
  id bigint generated always as identity primary key,
  site text not null,
  name text not null,
  props jsonb not null default '{}'::jsonb,
  visitor_id text not null default '',
  session_id text not null default '',
  created_at timestamptz not null default now()
);
create index if not exists analytics_events_site_time on public.analytics_events (site, created_at desc);
alter table public.analytics_events enable row level security;
create policy "tracker can insert" on public.analytics_events for insert to anon, authenticated with check (true);
create policy "owner can read"   on public.analytics_events for select to authenticated using (true);
alter publication supabase_realtime add table public.analytics_events;

create table if not exists public.nexora_admin_state (
  owner text primary key,
  state jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.nexora_admin_state enable row level security;
create policy "owner read state"   on public.nexora_admin_state for select to anon, authenticated using (owner = 'ansh4013');
create policy "owner upsert state" on public.nexora_admin_state for insert to anon, authenticated with check (owner = 'ansh4013');
create policy "owner update state" on public.nexora_admin_state for update to anon, authenticated using (owner = 'ansh4013') with check (owner = 'ansh4013');
