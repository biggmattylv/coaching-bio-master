-- CoachingBio Supabase Database Schema & Storage Setup
create table if not exists public.cards (
    id uuid default gen_random_uuid() primary key,
    slug text unique not null,
    full_name text not null,
    role_type text not null default 'player',
    team_name text not null,
    avatar_url text,
    video_url text,
    gallery_urls text[],
    calendar_link text,
    payment_link text,
    metrics jsonb default '{}'::jsonb,
    created_at timestamp with time zone default timezone('utc'::text, now()) not null,
    updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);
alter table public.cards enable row level security;
create policy "Public cards are viewable by everyone." on public.cards for select using (true);
create policy "Admins can insert cards." on public.cards for insert with check (true);
create policy "Admins can update cards." on public.cards for update using (true);
create policy "Admins can delete cards." on public.cards for delete using (true);
