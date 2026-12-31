-- Kullanıcı sayfaları (31.12.2026): biyografi, sosyal hesaplar, öne çıkan yerler, takip, mekan takibi, yorum, fotoğraf paylaşımı, bildirme.
-- İlke: tabloya herkes yalnız kendi satırını yazar / siler; başkasını okuma yalnız fonksiyonlarla. E-posta hiçbir yerde dönmez.

alter table public.profil
  add column if not exists bio text check (bio is null or char_length(bio) between 1 and 160),
  add column if not exists sosyal jsonb not null default '{}'::jsonb,
  add column if not exists one_cikan text[] not null default '{}',
  add column if not exists puan_gizli boolean not null default false,
  add column if not exists takip_gizli boolean not null default false;
create or replace function private.sosyal_gecerli(s jsonb) returns boolean language sql immutable set search_path to '' as $$
  select jsonb_typeof(s) = 'object' and (select count(*) from jsonb_object_keys(s)) <= 8 and not exists (
    select 1 from jsonb_each(s) e where jsonb_typeof(e.value) <> 'string' or not case
      when e.key in ('instagram','x','facebook','snapchat','tiktok','youtube') then e.value #>> '{}' ~ '^[A-Za-z0-9._-]{1,60}$'
      when e.key = 'web' then e.value #>> '{}' ~ '^https://[^\s<>"'']{3,200}$' else false end) $$;
grant usage on schema private to authenticated;
grant execute on function private.sosyal_gecerli(jsonb) to authenticated;
alter table public.profil drop constraint if exists profil_sosyal_gecerli;
alter table public.profil add constraint profil_sosyal_gecerli check (private.sosyal_gecerli(sosyal));
alter table public.profil drop constraint if exists profil_one_cikan_sinir;
alter table public.profil add constraint profil_one_cikan_sinir check (cardinality(one_cikan) <= 6);
grant select (bio, sosyal, one_cikan, puan_gizli, takip_gizli), update (bio, sosyal, one_cikan, puan_gizli, takip_gizli) on public.profil to authenticated;

create table if not exists public.takip (
  takip_eden uuid not null default auth.uid() references public.profil(id) on delete cascade,
  takip_edilen uuid not null references public.profil(id) on delete cascade,
  zaman timestamptz not null default now(), primary key (takip_eden, takip_edilen), check (takip_eden <> takip_edilen));
create index if not exists takip_edilen_idx on public.takip (takip_edilen, zaman desc);
create table if not exists public.mekan_takip (
  kullanici uuid not null default auth.uid() references public.profil(id) on delete cascade,
  mekan_id text not null references public.mekan(id) on delete cascade on update cascade,
  zaman timestamptz not null default now(), primary key (kullanici, mekan_id));
create index if not exists mekan_takip_mekan_idx on public.mekan_takip (mekan_id);
create table if not exists public.yorum (
  id uuid primary key default gen_random_uuid(),
  kullanici uuid not null default auth.uid() references public.profil(id) on delete cascade,
  mekan_id text not null references public.mekan(id) on delete cascade on update cascade,
  metin text not null check (char_length(btrim(metin)) between 2 and 1000),
  gizli boolean not null default false, olusturma timestamptz not null default now(), guncelleme timestamptz not null default now(),
  unique (kullanici, mekan_id));
create index if not exists yorum_mekan_idx on public.yorum (mekan_id, olusturma desc);
create table if not exists public.paylasim (
  id uuid primary key default gen_random_uuid(),
  kullanici uuid not null default auth.uid() references public.profil(id) on delete cascade,
  mekan_id text references public.mekan(id) on delete set null on update cascade,
  yol text not null unique, kucuk_yol text not null, genislik integer, yukseklik integer,
  aciklama text check (aciklama is null or char_length(aciklama) between 1 and 300),
  gizli boolean not null default false, olusturma timestamptz not null default now(),
  check (yol ~ ('^' || kullanici::text || '/[0-9a-f-]{36}\.webp$') and kucuk_yol ~ ('^' || kullanici::text || '/[0-9a-f-]{36}-k\.webp$')));
create index if not exists paylasim_kullanici_idx on public.paylasim (kullanici, olusturma desc);
create index if not exists paylasim_mekan_idx on public.paylasim (mekan_id, olusturma desc);
create table if not exists public.icerik_bildirim (
  id bigint generated always as identity primary key,
  bildiren uuid not null default auth.uid() references public.profil(id) on delete cascade,
  tur text not null check (tur in ('foto','yorum','profil')), hedef uuid not null,
  neden text not null check (char_length(neden) between 1 and 300),
  durum text not null default 'bekliyor' check (durum in ('bekliyor','kapandi')), zaman timestamptz not null default now(),
  unique (bildiren, tur, hedef));

alter table public.takip enable row level security;
alter table public.mekan_takip enable row level security;
alter table public.yorum enable row level security;
alter table public.paylasim enable row level security;
alter table public.icerik_bildirim enable row level security;
revoke all on public.takip, public.mekan_takip, public.yorum, public.paylasim, public.icerik_bildirim from anon, authenticated;
grant select, delete on public.takip, public.mekan_takip, public.yorum, public.paylasim to authenticated;
grant insert (takip_edilen) on public.takip to authenticated;
grant insert (mekan_id) on public.mekan_takip to authenticated;
grant insert (mekan_id, metin), update (metin) on public.yorum to authenticated;
grant insert (mekan_id, yol, kucuk_yol, genislik, yukseklik, aciklama), update (aciklama, mekan_id) on public.paylasim to authenticated;
grant insert (tur, hedef, neden) on public.icerik_bildirim to authenticated;
do $$ declare t text; s text; begin
  foreach t in array array['takip','mekan_takip','yorum','paylasim'] loop
    s := case when t = 'takip' then 'takip_eden' else 'kullanici' end;
    execute format('drop policy if exists %I on public.%I', t || '_kendi_oku', t);
    execute format('drop policy if exists %I on public.%I', t || '_kendi_ekle', t);
    execute format('drop policy if exists %I on public.%I', t || '_kendi_sil', t);
    execute format('create policy %I on public.%I for select to authenticated using (%I = (select auth.uid()))', t || '_kendi_oku', t, s);
    execute format('create policy %I on public.%I for insert to authenticated with check (%I = (select auth.uid()))', t || '_kendi_ekle', t, s);
    execute format('create policy %I on public.%I for delete to authenticated using (%I = (select auth.uid()))', t || '_kendi_sil', t, s);
  end loop;
  foreach t in array array['yorum','paylasim'] loop
    execute format('drop policy if exists %I on public.%I', t || '_kendi_guncelle', t);
    execute format('create policy %I on public.%I for update to authenticated using (kullanici = (select auth.uid())) with check (kullanici = (select auth.uid()))', t || '_kendi_guncelle', t);
  end loop;
end $$;
drop policy if exists bildirim_ekle on public.icerik_bildirim;
create policy bildirim_ekle on public.icerik_bildirim for insert to authenticated with check (bildiren = (select auth.uid()));

-- Kötüye kullanıma karşı sınırlar.
create or replace function private.sosyal_sinir() returns trigger language plpgsql security definer set search_path to '' as $$
declare n int; g int;
begin
  if tg_table_name = 'takip' then
    select count(*), count(*) filter (where zaman > now() - interval '1 day') into n, g from public.takip where takip_eden = new.takip_eden;
    if n >= 5000 or g >= 300 then raise exception 'Takip sınırına ulaşıldı' using errcode = 'P0001', hint = 'sinir'; end if;
  elsif tg_table_name = 'mekan_takip' then
    select count(*) into n from public.mekan_takip where kullanici = new.kullanici;
    if n >= 2000 then raise exception 'Mekan takip sınırına ulaşıldı' using errcode = 'P0001', hint = 'sinir'; end if;
  elsif tg_table_name = 'yorum' then
    select count(*) into g from public.yorum where kullanici = new.kullanici and olusturma > now() - interval '1 day';
    if g >= 30 then raise exception 'Bugünlük yorum sınırına ulaşıldı' using errcode = 'P0001', hint = 'sinir'; end if;
    if not exists (select 1 from public.mekan m where m.id = new.mekan_id and m.durum = 'acik') then raise exception 'Yer bulunamadı' using errcode = 'P0001'; end if;
  elsif tg_table_name = 'paylasim' then
    select count(*), count(*) filter (where olusturma > now() - interval '1 day') into n, g from public.paylasim where kullanici = new.kullanici;
    if n >= 500 or g >= 30 then raise exception 'Fotoğraf sınırına ulaşıldı' using errcode = 'P0001', hint = 'sinir'; end if;
  elsif tg_table_name = 'icerik_bildirim' then
    select count(*) into g from public.icerik_bildirim where bildiren = new.bildiren and zaman > now() - interval '1 day';
    if g >= 50 then raise exception 'Bugünlük bildirim sınırına ulaşıldı' using errcode = 'P0001', hint = 'sinir'; end if;
  end if;
  return new;
end $$;
do $$ declare t text; begin foreach t in array array['takip','mekan_takip','yorum','paylasim','icerik_bildirim'] loop
  execute format('drop trigger if exists sosyal_sinir on public.%I', t);
  execute format('create trigger sosyal_sinir before insert on public.%I for each row execute function private.sosyal_sinir()', t);
end loop; end $$;
create or replace function private.yorum_damga() returns trigger language plpgsql set search_path to '' as $$ begin new.guncelleme := now(); return new; end $$;
drop trigger if exists yorum_damga on public.yorum;
create trigger yorum_damga before update of metin on public.yorum for each row execute function private.yorum_damga();

-- Fotoğraf deposu: <kullanıcı uuid>/<uuid>.webp ve küçük hâli -k.webp; tarayıcıda küçültülür, konum bilgisi (EXIF) silinir.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('kullanici-foto', 'kullanici-foto', true, 1048576, array['image/webp'])
on conflict (id) do update set public = true, file_size_limit = 1048576, allowed_mime_types = array['image/webp'];
drop policy if exists "kullanici-foto kendi yukler" on storage.objects;
drop policy if exists "kullanici-foto kendi okur" on storage.objects;
drop policy if exists "kullanici-foto kendi siler" on storage.objects;
create policy "kullanici-foto kendi yukler" on storage.objects for insert to authenticated with check (bucket_id = 'kullanici-foto' and (storage.foldername(name))[1] = (select auth.uid())::text and exists (select 1 from public.profil p where p.id = (select auth.uid())));
create policy "kullanici-foto kendi okur" on storage.objects for select to authenticated using (bucket_id = 'kullanici-foto' and ((storage.foldername(name))[1] = (select auth.uid())::text or (select private.yonetici_mi())));
create policy "kullanici-foto kendi siler" on storage.objects for delete to authenticated using (bucket_id = 'kullanici-foto' and ((storage.foldername(name))[1] = (select auth.uid())::text or (select private.yonetici_mi())));

-- Puan: giriş yapmış kişinin puanı hesabına bağlanır (kişi başına bir); misafir cihaz numarasıyla devam eder.
alter table public.puan add column if not exists kullanici uuid references public.profil(id) on delete cascade;
create index if not exists puan_kullanici_idx on public.puan (kullanici, guncellenme desc) where kullanici is not null;
create or replace function public.puan_ver(p_cihaz uuid, p_mekan text, p_puan smallint) returns void language plpgsql security definer set search_path to '' as $$
declare u uuid := (select p.id from public.profil p where p.id = auth.uid()); c uuid := coalesce(u, p_cihaz);
begin
  if c is null or p_mekan is null then raise exception 'cihaz ve mekan gerekli'; end if;
  -- Misafir, başkasının hesabına ait satıra dokunamaz.
  if u is null and exists (select 1 from public.profil p where p.id = c) then raise exception 'giris gerekli' using errcode = '42501'; end if;
  if p_puan is null then delete from public.puan where cihaz = c and mekan_id = p_mekan; return; end if;
  if p_puan not between 1 and 5 then raise exception 'puan 1-5 arasi olmali'; end if;
  if not exists (select 1 from public.mekan m where m.id = p_mekan and m.durum = 'acik'
      and coalesce((select k.puanlama from public.kategori_ayar k where k.kategori = m.kategori), true)) then raise exception 'puanlama_kapali'; end if;
  if u is not null and p_cihaz is not null and p_cihaz <> u then delete from public.puan where cihaz = p_cihaz and mekan_id = p_mekan and kullanici is null; end if;
  insert into public.puan (cihaz, mekan_id, puan, kullanici) values (c, p_mekan, p_puan, u)
    on conflict (cihaz, mekan_id) do update set puan = excluded.puan, guncellenme = now();
end $$;

-- Kendi durumum: puanlarım ve takiplerim (giriş sonrası bir kez okunur).
create or replace function public.sosyal_durumum() returns json language sql stable security definer set search_path to '' as $$
  select json_build_object(
    'puanlar', coalesce((select json_object_agg(p.mekan_id, p.puan) from public.puan p where p.kullanici = auth.uid()), '{}'::json),
    'mekanlar', coalesce((select json_agg(t.mekan_id order by t.zaman desc) from public.mekan_takip t where t.kullanici = auth.uid()), '[]'::json)) $$;

create or replace function public.profil_getir(p_kullanici_adi text) returns json language sql stable security definer set search_path to '' as $$
  select json_build_object(
    'id', p.id, 'kullanici_adi', p.kullanici_adi, 'ad', p.ad, 'foto', p.foto, 'olusturma', p.olusturma, 'benim', p.id = auth.uid(),
    'bio', p.bio, 'sosyal', p.sosyal, 'takip_gizli', p.takip_gizli, 'puan_gizli', p.puan_gizli,
    'takip_ediyorum', exists (select 1 from public.takip t where t.takip_eden = auth.uid() and t.takip_edilen = p.id),
    'beni_takip', exists (select 1 from public.takip t where t.takip_eden = p.id and t.takip_edilen = auth.uid()),
    'sayilar', json_build_object(
      'takipci', (select count(*) from public.takip t where t.takip_edilen = p.id),
      'takip', (select count(*) from public.takip t where t.takip_eden = p.id),
      'mekan', (select count(*) from public.mekan_takip t join public.mekan m on m.id = t.mekan_id and m.durum = 'acik' where t.kullanici = p.id),
      'foto', (select count(*) from public.paylasim f where f.kullanici = p.id and not f.gizli)),
    'one_cikan', coalesce((select json_agg(o.id order by o.sira) from unnest(p.one_cikan) with ordinality o(id, sira) join public.mekan m on m.id = o.id and m.durum = 'acik'), '[]'::json),
    'mekanlar', case when p.takip_gizli and p.id is distinct from auth.uid() then '[]'::json else coalesce((select json_agg(x.mekan_id) from (
      select t.mekan_id from public.mekan_takip t join public.mekan m on m.id = t.mekan_id and m.durum = 'acik' where t.kullanici = p.id order by t.zaman desc limit 60) x), '[]'::json) end,
    'puanlar', case when p.puan_gizli and p.id is distinct from auth.uid() then '[]'::json else coalesce((select json_agg(json_build_object('mekan', x.mekan_id, 'puan', x.puan, 'zaman', x.guncellenme)) from (
      select r.mekan_id, r.puan, r.guncellenme from public.puan r join public.mekan m on m.id = r.mekan_id and m.durum = 'acik' where r.kullanici = p.id order by r.guncellenme desc limit 60) x), '[]'::json) end,
    'yorumlar', coalesce((select json_agg(json_build_object('id', x.id, 'mekan', x.mekan_id, 'metin', x.metin, 'zaman', x.olusturma)) from (
      select y.id, y.mekan_id, y.metin, y.olusturma from public.yorum y join public.mekan m on m.id = y.mekan_id and m.durum = 'acik' where y.kullanici = p.id and not y.gizli order by y.olusturma desc limit 60) x), '[]'::json),
    'fotolar', coalesce((select json_agg(json_build_object('id', x.id, 'yol', x.yol, 'kucuk_yol', x.kucuk_yol, 'genislik', x.genislik, 'yukseklik', x.yukseklik, 'aciklama', x.aciklama, 'mekan', x.mekan_id, 'zaman', x.olusturma, 'benim', x.kullanici = auth.uid())) from (
      select f.* from public.paylasim f where f.kullanici = p.id and not f.gizli order by f.olusturma desc limit 90) x), '[]'::json),
    'listeler', coalesce((
      select json_agg(json_build_object('id', l.id, 'ad', l.ad, 'tur', l.tur, 'guncelleme', l.guncelleme,
        'mekanlar', private.liste_mekanlari_json(l.id), 'yerler', private.liste_yerleri_json(l.id),
        'kayit_sayisi', (select count(*) from public.liste_kayit k where k.liste_id = l.id),
        'kaydettim', exists (select 1 from public.liste_kayit k where k.liste_id = l.id and k.sahip = auth.uid()))
        order by (l.tur = 'favori') desc, l.olusturma)
      from public.liste l where l.sahip = p.id and l.gorunurluk = 'herkes'), '[]'::json))
  from public.profil p where p.kullanici_adi = lower(ltrim(btrim(coalesce(p_kullanici_adi, '')), '@')) $$;

-- Takipçiler / takip edilenler (sahibi gizlediyse yalnız kendisi görür; sayı yine görünür).
create or replace function public.takip_listesi(p_kullanici_adi text, p_tur text, p_offset int default 0) returns json language sql stable security definer set search_path to '' as $$
  with p as (select id, takip_gizli from public.profil where kullanici_adi = lower(ltrim(btrim(coalesce(p_kullanici_adi, '')), '@')))
  select case when not exists (select 1 from p) or (select takip_gizli and id is distinct from auth.uid() from p) then json_build_object('gizli', true, 'kisiler', '[]'::json)
  else json_build_object('gizli', false, 'kisiler', coalesce((select json_agg(json_build_object('id', x.id, 'kullanici_adi', x.kullanici_adi, 'ad', x.ad, 'foto', x.foto, 'benim', x.id = auth.uid(),
      'takip_ediyorum', exists (select 1 from public.takip b where b.takip_eden = auth.uid() and b.takip_edilen = x.id))) from (
    select k.id, k.kullanici_adi, k.ad, k.foto from public.takip t join public.profil k on k.id = case when p_tur = 'takipci' then t.takip_eden else t.takip_edilen end
    where case when p_tur = 'takipci' then t.takip_edilen else t.takip_eden end = (select id from p) order by t.zaman desc limit 50 offset greatest(coalesce(p_offset, 0), 0)) x), '[]'::json)) end $$;

-- Bir yerin topluluk bilgisi: yorumlar, kullanıcı fotoğrafları, takipçi sayısı.
create or replace function public.mekan_topluluk(p_mekan text) returns json language sql stable security definer set search_path to '' as $$
  select json_build_object(
    'takipci', (select count(*) from public.mekan_takip t where t.mekan_id = p_mekan),
    'yorum_sayisi', (select count(*) from public.yorum y where y.mekan_id = p_mekan and not y.gizli),
    'yorumlar', coalesce((select json_agg(json_build_object('id', x.id, 'metin', x.metin, 'zaman', x.olusturma, 'duzenlendi', x.guncelleme > x.olusturma + interval '1 minute', 'kullanici_adi', x.kullanici_adi, 'ad', x.ad, 'foto', x.foto, 'puan', x.puan, 'benim', x.kullanici = auth.uid())) from (
      select y.*, k.kullanici_adi, k.ad, k.foto, case when k.puan_gizli then null else r.puan end puan from public.yorum y join public.profil k on k.id = y.kullanici
        left join public.puan r on r.kullanici = y.kullanici and r.mekan_id = y.mekan_id
      where y.mekan_id = p_mekan and not y.gizli order by (y.kullanici = auth.uid()) desc nulls last, y.olusturma desc limit 100) x), '[]'::json),
    'fotolar', coalesce((select json_agg(json_build_object('id', x.id, 'yol', x.yol, 'kucuk_yol', x.kucuk_yol, 'genislik', x.genislik, 'yukseklik', x.yukseklik, 'aciklama', x.aciklama, 'mekan', x.mekan_id, 'zaman', x.olusturma, 'kullanici_adi', x.kullanici_adi, 'benim', x.kullanici = auth.uid())) from (
      select f.*, k.kullanici_adi from public.paylasim f join public.profil k on k.id = f.kullanici where f.mekan_id = p_mekan and not f.gizli order by f.olusturma desc limit 60) x), '[]'::json)) $$;

drop function if exists public.kullanici_ara(text);
create function public.kullanici_ara(p_metin text) returns table(kullanici_adi text, ad text, liste_sayisi integer, foto text, takipci integer) language sql stable security definer set search_path to '' as $$
  with q as (select lower(ltrim(btrim(coalesce(p_metin, '')), '@')) as m)
  select p.kullanici_adi, p.ad, (select count(*)::integer from public.liste l where l.sahip = p.id and l.gorunurluk = 'herkes'), p.foto,
    (select count(*)::integer from public.takip t where t.takip_edilen = p.id) tk
  from public.profil p, q
  where char_length(q.m) >= 2 and (p.kullanici_adi like replace(replace(q.m, '_', '\_'), '%', '\%') || '%' or position(q.m in p.kullanici_adi) > 0 or position(q.m in lower(coalesce(p.ad, ''))) > 0)
  order by (p.kullanici_adi = q.m) desc, (p.kullanici_adi like replace(replace(q.m, '_', '\_'), '%', '\%') || '%') desc, tk desc, p.kullanici_adi limit 20 $$;

-- Yönetim: bildirimler ve içerik gizleme.
create or replace function public.bildirim_listele() returns json language plpgsql stable security definer set search_path to '' as $$ begin
  if not private.yonetici_mi() then raise exception 'yetki yok' using errcode = '42501'; end if;
  return coalesce((select json_agg(x) from (select b.tur, b.hedef, count(*) sayi, max(b.zaman) zaman, array_agg(distinct b.neden) nedenler,
      case b.tur when 'yorum' then (select json_build_object('kullanici_adi', k.kullanici_adi, 'metin', y.metin, 'mekan', y.mekan_id, 'gizli', y.gizli) from public.yorum y join public.profil k on k.id = y.kullanici where y.id = b.hedef)
        when 'foto' then (select json_build_object('kullanici_adi', k.kullanici_adi, 'metin', f.aciklama, 'mekan', f.mekan_id, 'gizli', f.gizli, 'yol', f.kucuk_yol) from public.paylasim f join public.profil k on k.id = f.kullanici where f.id = b.hedef)
        else (select json_build_object('kullanici_adi', k.kullanici_adi, 'metin', k.bio, 'gizli', false) from public.profil k where k.id = b.hedef) end icerik
    from public.icerik_bildirim b where b.durum = 'bekliyor' group by b.tur, b.hedef order by count(*) desc, max(b.zaman) desc limit 200) x), '[]'::json);
end $$;
create or replace function public.bildirim_karar(p_tur text, p_hedef uuid, p_gizle boolean) returns void language plpgsql security definer set search_path to '' as $$ begin
  if not private.yonetici_mi() then raise exception 'yetki yok' using errcode = '42501'; end if;
  if p_gizle then
    if p_tur = 'yorum' then update public.yorum set gizli = true where id = p_hedef;
    elsif p_tur = 'foto' then update public.paylasim set gizli = true where id = p_hedef;
    elsif p_tur = 'profil' then update public.profil set bio = null, sosyal = '{}', foto = null where id = p_hedef; end if;
  end if;
  update public.icerik_bildirim set durum = 'kapandi' where tur = p_tur and hedef = p_hedef;
end $$;

revoke all on function public.sosyal_durumum(), public.takip_listesi(text, text, int), public.mekan_topluluk(text), public.kullanici_ara(text), public.bildirim_listele(), public.bildirim_karar(text, uuid, boolean), public.puan_ver(uuid, text, smallint), public.profil_getir(text) from public;
grant execute on function public.takip_listesi(text, text, int), public.mekan_topluluk(text), public.kullanici_ara(text), public.puan_ver(uuid, text, smallint), public.profil_getir(text) to anon, authenticated;
grant execute on function public.sosyal_durumum(), public.bildirim_listele(), public.bildirim_karar(text, uuid, boolean) to authenticated;
revoke execute on function public.sosyal_durumum(), public.bildirim_listele(), public.bildirim_karar(text, uuid, boolean) from anon;
notify pgrst, 'reload schema';
