"""Kısa bölüm 6 (dikey, 2. tekil şahıs anlatıcı): Ya çok sert bir babanın bedeninde uyansaydın?
hk = Haluk'un (baba) bedenindeki SEN, zy = abla Zeynep, mt = küçük Mert, nr = anlatıcı. Ek os = baba omzundan çekim."""
TITLE = "Ya Çok Sert Bir Babanın Bedeninde Uyansaydın?"
_K = dict(mt=(760,1), zy=(1010,1), hk=(1400,-1))
SCENES = [
 dict(loc="kitchen", table=1, cast=_K, lines=[
  ("nr","nr","Gözünü açıyorsun. Küçük bir çocuk simidini senden saklıyor.","worry","I:povsimit"),
  ("mt","mt","Baba, simidimi bitirebilir miyim?","worry","C"),
  ("hk","hk","Tabii ki bitirebilirsin. Neden soruyorsun?","shock","C"),
  ("zy","zy","Ama baba, beş dakika doldu. Kural bir.","worry","M",dict(os=1)),
  ("nr","nr","Ablası çekmeceden kırmızı bir defter çıkarıyor.","neutral","I:redbook"),
  ("nr","nr","Tam kırk kural. Hepsini bu baba yazmış.","neutral","I:rules1"),
  ("zy","zy","Kural dokuz. Evde koşmak yok.","sad","I:rules2"),
  ("zy","zy","Kural yirmi. Sofrada konuşmak yok.","sad","I:rules3"),
  ("nr","nr","Son kuralın altı iki kez çizilmiş.","neutral","I:rules4"),
  ("zy","zy","Bu evde kimse ağlamaz.","sad","C"),
  ("nr","nr","Sayfanın kenarında küçük bir anahtar resmi var.","neutral","I:keydraw"),
  ("mt","mt","Onu ablam çizdi. Ben daha okuyamıyorum.","sad","C"),
  ("zy","zy","Anahtar sesini duyunca oyuncaklarını saklıyor.","sad","I:strip"),
  ("nr","nr","Boğazın düğümleniyor. Defterin ilk sayfasını açıyorsun.","sad","C",dict(f="hk")),
  ("nr","nr","Orada bir çocuğun adı yazıyor. Haluk, sekiz yaşında.","sad","I:firstpage"),
  ("hk","hk","Bu kuralları bana da babam yazmış.","sad","C"),
  ("nr","nr","Eline kalemi alıyorsun ve bütün kuralların üstünü çiziyorsun.","happy","I:strike"),
  ("hk","hk","Yeni kural. Bu evde herkes gülebilir!","happy","I:newrule"),
  ("mt","mt","Ağlamak da serbest mi?","worry","M",dict(os=1)),
  ("hk","hk","Evet. Babalar bile ağlayabilir.","happy","C"),
  ("nr","nr","Tam o anda kapıda bir anahtar sesi duyuluyor.","worry","I:lock"),
  ("nr","nr","Gelen, o kuralları ilk yazan adam. Yani dede!","shock","I:dede"),
  ("nr","nr","Devamı için takip et. Sen hangi kuralı silerdin?","shock","C",dict(f="hk"))]),
]
