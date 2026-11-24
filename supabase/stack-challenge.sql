-- The Stack Method: the 14-day challenge. Run once in the Supabase SQL editor, after stack-admin.sql and stack-team.sql.
-- A row is added when a buyer ticks "I'm in" before checkout. The admin page reads and updates it.

create table if not exists public.stack_challenge (
  id bigint generated always as identity primary key,
  at timestamptz not null default now(),
  email text not null,
  product text not null,             -- spanish, french, german, urdu, arabic-egyptian, arabic-saudi, bundle
  status text not null default 'joined',  -- joined, photos, call, refunded, missed
  note text,
  updated_at timestamptz not null default now()
);
create index if not exists stack_challenge_at_idx on public.stack_challenge (at);
create index if not exists stack_challenge_email_idx on public.stack_challenge (lower(email));

alter table public.stack_challenge enable row level security;

-- Anyone can join (one insert per tick). Only an email, a product and the default status are allowed in.
drop policy if exists "stack join challenge" on public.stack_challenge;
create policy "stack join challenge" on public.stack_challenge for insert to anon, authenticated
  with check (
    status = 'joined'
    and note is null
    and char_length(email) between 5 and 120
    and email ~ '^[^@\s]+@[^@\s]+\.[^@\s]+$'
    and product in ('spanish','french','german','urdu','arabic-egyptian','arabic-saudi','bundle')
  );

-- Only the owner and partners can see or change the list.
drop policy if exists "stack admin reads challenge" on public.stack_challenge;
create policy "stack admin reads challenge" on public.stack_challenge for select to authenticated using (public.stack_is_admin());
drop policy if exists "stack admin updates challenge" on public.stack_challenge;
create policy "stack admin updates challenge" on public.stack_challenge for update to authenticated
  using (public.stack_is_admin()) with check (public.stack_is_admin() and status in ('joined','photos','call','refunded','missed'));
drop policy if exists "stack admin deletes challenge" on public.stack_challenge;
create policy "stack admin deletes challenge" on public.stack_challenge for delete to authenticated using (public.stack_is_admin());

-- Stop one person flooding the list: at most 5 joins from the same email in a day.
create or replace function public.stack_challenge_guard() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  new.email := lower(trim(new.email));
  if (select count(*) from stack_challenge c where lower(c.email) = new.email and c.at > now() - interval '1 day') >= 5 then
    raise exception 'Too many sign-ups from this email today';
  end if;
  return new;
end $$;
drop trigger if exists stack_challenge_guard on public.stack_challenge;
create trigger stack_challenge_guard before insert on public.stack_challenge
  for each row execute function public.stack_challenge_guard();
