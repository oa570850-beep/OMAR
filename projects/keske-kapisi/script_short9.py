"""Kısa bölüm 9 (dikey, 2. tekil şahıs): okulun en sert öğretmeninin bedeninde uyanmak. og = öğretmenin bedenindeki SEN"""
TITLE = "Ya En Sert Öğretmenin Bedeninde Uyansaydın?"
_C = dict(og=(620,1), cn=(1010,-1), dz=(1290,-1))
SCENES = [
 dict(loc="school", cast=_C, lines=[
  ("nr","nr","Gözünü açıyorsun. Bütün sınıf nefesini tutmuş sana bakıyor.","shock","I:povsinif"),
  ("cn","cn","Öğretmenim, ne olur sıfır vermeyin!","worry","C"),
  ("og","og","Öğretmenim mi? Ben mi?","shock","C"),
  ("nr","nr","Okulun en sert öğretmeni sensin. Herkes sana Sıfırcı diyor.","neutral","I:sifir"),
  ("dz","dz","Geçen hafta gülen birine ceza verdi!","worry","C")]),
 dict(loc="school", cast=dict(og=(820,1)), lines=[
  ("nr","nr","Zil çalıyor. Çantanda iki beslenme kutusu var. Birinde isim yok.","neutral","I:ikikutu"),
  ("nr","nr","Defterine de her gün aynı şeyi yazmışsın.","neutral","I:defter"),
  ("og","og","Can yine aç geldi. Kutuyu dolaba bırak. Kimse görmesin.","sad","I:defter2")]),
 dict(loc="school", cast=dict(og=(560,1), cn=(1010,-1)), lines=[
  ("cn","cn","Yine biri yemeğini unutmuş! Çok şanslıyım!","happy","I:dolap"),
  ("nr","nr","Kimse unutmamış. İki yıldır o kutuyu sen koyuyorsun.","sad","C",dict(f="og")),
  ("nr","nr","Defterin arasından eski bir fotoğraf düşüyor.","neutral","I:nermin"),
  ("og","og","Ben de okula aç giderdim. Kimse fark etmedi.","sad","C"),
  ("nr","nr","Bu sefer kutuya küçük bir not ekliyorsun.","happy","I:notkutu"),
  ("cn","cn","Öğretmenim, hep siz miydiniz?","sad","C"),
  ("og","og","Bu, ikimizin sırrı.","happy","C"),
  ("nr","nr","Ertesi sabah masanda bir kutu duruyor. İçinde yarım simit var.","happy","I:simitkutu"),
  ("cn","cn","Bugün de ben paylaşıyorum, öğretmenim.","happy","C"),
  ("nr","nr","Sana sessizce iyilik yapan kimdi?","happy","C",dict(f="og"))]),
]
