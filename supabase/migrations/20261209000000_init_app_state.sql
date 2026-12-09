create table if not exists public.app_state (
  id text primary key,
  payload jsonb not null,
  updated_at timestamptz default now()
);

alter table public.app_state enable row level security;

drop policy if exists "Allow all app_state" on public.app_state;
create policy "Allow all app_state" on public.app_state
  for all using (true) with check (true);
