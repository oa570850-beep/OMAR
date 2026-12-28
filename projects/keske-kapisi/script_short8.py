"""Kısa bölüm 8 (dikey): Sert baba, 2. bölüm. SEN hâlâ Haluk'un bedenindesin; dd = kuralları ilk yazan dede"""
TITLE = "Kuralları Yazan Dede Geldi!"
SCENES = [
 dict(loc="kitchen", table=1, cast=dict(mt=(560,1), zy=(800,1), hk=(1080,1), dd=(1450,-1)), lines=[
  ("nr","nr","Kapıda, bu evin kırk kuralını ilk yazan adam duruyor.","shock","I:dede"),
  ("dd","dd","Bu evde kim gülüyor?","angry","C"),
  ("nr","nr","Sen hâlâ Haluk'un bedenindesin. Ve dizlerin titriyor.","worry","C",dict(f="hk")),
  ("mt","mt","Abla, oyuncağımı sakla!","worry","C"),
  ("dd","dd","Bana defteri getir, Haluk.","angry","C"),
  ("nr","nr","Ama bütün kuralların üstü çizilmiş.","worry","I:struck"),
  ("dd","dd","Bunu kim yaptı?","angry","C"),
  ("hk","hk","Ben yaptım, baba.","worry","C"),
  ("dd","dd","Bu evde kimse ağlamaz! Sana böyle öğrettim.","angry","C"),
  ("zy","zy","Peki sana kim öğretti, dede?","worry","C"),
  ("nr","nr","Dede susuyor. Bunu ona hiç kimse sormamış.","sad","C",dict(f="dd")),
  ("nr","nr","Cebinden küçük, yıpranmış bir kâğıt çıkarıyor.","neutral","I:slip"),
  ("nr","nr","Üstünde tek bir kural var. Yazan da onun babası.","sad","I:slip2"),
  ("dd","dd","Altı yaşındaydım.","sad","C"),
  ("mt","mt","Sen de mi oyuncağını sakladın, dede?","sad","C"),
  ("dd","dd","Evet. Altmış yıldır cebimde.","sad","I:horse"),
  ("nr","nr","Mert kalemi alıyor. Yazamıyor ama çizebiliyor.","happy","I:draw"),
  ("mt","mt","Yeni kural! Dede de oynayabilir.","happy","C"),
  ("nr","nr","Altmış yıl sonra dedenin gözünden ilk yaş düşüyor.","sad","C",dict(f="dd")),
  ("hk","hk","Ağlamak serbest, baba.","happy","C"),
  ("dd","dd","Peki, bana da simit var mı?","happy","C"),
  ("nr","nr","Artık anahtar sesini duyunca kimse saklanmıyor. Herkes kapıya koşuyor.","happy","I:strip2"),
  ("nr","nr","Sen evindeki hangi kuralı silerdin?","happy","C",dict(f="mt"))]),
]
