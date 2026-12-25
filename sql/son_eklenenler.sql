-- Keşfet > "Son eklenenler" (25.12.2026). Eski mekan_eklenme() bütün değişiklik geçmişini tarıyordu (4,5 sn; anon sınırı 3 sn).
-- Kısmi indeks yalnız ekleme satırlarını tutar; yeni fonksiyon seçili il ve kategorinin en son 1000 eklenenini tek istekte verir.
-- mekan_eklenme() duruyor: açık kalmış eski sayfalar kullanıyor, indeksle o da hızlanır.
create index if not exists degisiklik_mekan_ekleme on public.degisiklik (zaman desc) include (mekan_id)
  where tablo = 'mekan' and islem = 'INSERT';

create or replace function public.mekan_eklenme_son(p_il text, p_kategori text default null)
returns table(mekan_id text, eklenme timestamptz)
language sql stable security definer set search_path = '' as $$
  -- offset 0: sıra sabit kalsın diye (önce ekleme satırları, sonra kimlikle mekan). Onsuz planlayıcı mekan tablosunu tarıyor: 20 sn.
  select d.mekan_id, d.zaman
  from public.degisiklik d
  cross join lateral (select x.il, x.durum, x.kategori, x.ozellikler->'ek_kategori' ek from public.mekan x where x.id = d.mekan_id offset 0) m
  where d.tablo = 'mekan' and d.islem = 'INSERT' and m.durum = 'acik' and m.il = p_il
    and (p_kategori is null or m.kategori = p_kategori or m.ek ? p_kategori)
  order by d.zaman desc
  limit 1000
$$;
revoke all on function public.mekan_eklenme_son(text, text) from public;
grant execute on function public.mekan_eklenme_son(text, text) to anon, authenticated;
