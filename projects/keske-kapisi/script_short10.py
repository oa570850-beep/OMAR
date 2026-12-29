"""Kısa bölüm 10 (dikey): aynadaki Deniz dışarı çıkar. ay = ayna Deniz"""
TITLE = "Aynadaki Ben Dışarı Çıktı!"
SCENES = [
 dict(loc="yatak", cast=dict(dz=(700,1), ay=(1070,-1)), lines=[
  ("dz","dz","Aynadaki Deniz bana göz kırptı. Ama ben kırpmadım!","shock","I:ayna"),
  ("ay","ay","Selam! Sonunda çıkabildim.","happy","C"),
  ("dz","dz","Sen kimsin?","shock","C"),
  ("ay","ay","Ben senim. Ama tersinden. Ödeve bayılırım!","sly","C"),
  ("dz","dz","O zaman sen okula, ben uykuya!","happy","C")]),
 dict(loc="school", cast=dict(og=(620,1), ay=(1050,-1)), lines=[
  ("og","og","Deniz, yüz almışsın! Tam yüz!","shock","I:yuz"),
  ("ay","ay","Az bile, öğretmenim.","sly","C")]),
 dict(loc="kitchen", cast=dict(bb=(430,1), el=(800,1), ay=(1150,-1)), lines=[
  ("bb","bb","Brokoliyi bitirdi! Hem de hepsini!","shock","I:brokoli"),
  ("el","el","Bulaşıkları da yıkadı! Anne, bu çocuk hasta!","shock","C"),
  ("ay","ay","Yarın da çamaşırları yıkarım.","sly","C")]),
 dict(loc="yatak", cast=dict(dz=(700,1), ay=(1070,-1)), lines=[
  ("dz","dz","Dur! Neden benim yatağımda sen yatıyorsun?","worry","C"),
  ("ay","ay","Artık herkes beni seviyor. Sen aynaya gir.","sly","C"),
  ("dz","dz","Elim! Elim cama dönüşüyor!","shock","I:camel")]),
 dict(loc="kitchen", cast=dict(an=(620,1), ay=(1010,-1)), lines=[
  ("an","an","Deniz, bana her günkü gibi bir resim çizer misin?","happy","C"),
  ("ay","ay","Resim mi? Resim gereksiz.","neutral","C"),
  ("an","an","Sen benim oğlum değilsin.","angry","C")]),
 dict(loc="kitchen", cast=dict(an=(640,1), dz=(1010,-1)), lines=[
  ("dz","dz","Anne! Gerçek Deniz benim!","sad","C"),
  ("an","an","Benim oğlum brokoliyi hiç sevmez. Ama her gün bana bir resim çizer.","happy","I:drawing"),
  ("an","an","Ben kusursuz çocuk istemiyorum. Seni istiyorum.","happy","C"),
  ("dz","dz","Ayna kapandı. Ama üstünde bir çatlak var.","worry","I:ayna2")]),
 dict(loc="yatak", cast=dict(dz=(700,1), el=(1070,-1)), lines=[
  ("el","el","Bütün ödevlerini yaptım, canım kardeşim.","happy","C",dict(f="el")),
  ("dz","dz","Abla? Sen hangi ablasın?","shock","I:ayna3")]),
]
