"""Kısa bölüm 7 (dikey): Huysuz komşu, 2. bölüm. SEN bu kez Can'ın bedenindesin; cm = Rıza Amca'nın kardeşi Cemal"""
TITLE = "Huysuz Komşunun Kapısını Çaldın!"
SCENES = [
 dict(loc="street", cast=dict(cn=(820,1), dz=(1120,-1)), lines=[
  ("nr","nr","Dün bu kapının arkasındaki huysuz adam sendin.","worry","I:knock"),
  ("nr","nr","Bugün Can'ın bedenindesin. Ve onun sırrını biliyorsun.","shock","C",dict(f="cn")),
  ("dz","dz","Can, delirdin mi? O kapı çalınmaz!","shock","C"),
  ("cn","cn","İki yüz on dört gündür çalınmasını bekliyor.","sad","C")]),
 dict(loc="oda", cast=dict(rz=(820,1)), lines=[
  ("nr","nr","İçeride Rıza Amca takvimdeki notu okuyor.","neutral","I:geldiler"),
  ("rz","rz","Kim geldi? Ben neden hatırlamıyorum?","shock","C"),
  ("nr","nr","Tam o anda kapı çalıyor.","shock","I:bell"),
  ("rz","rz","Topunuz burada değil! Gidin!","angry","C")]),
 dict(loc="oda", cast=dict(rz=(560,1), cn=(900,-1), dz=(1170,-1)), lines=[
  ("cn","cn","Top için gelmedik. Çay içmeye geldik.","happy","C"),
  ("rz","rz","Çay mı? Benimle mi?","shock","C"),
  ("nr","nr","Masada yine iki bardak var. Biri yine boş.","sad","I:tea"),
  ("cn","cn","Bu bardak kimin, Rıza Amca?","worry","C"),
  ("rz","rz","Kardeşim Cemal'in. Otuz yıldır küsüz.","sad","C"),
  ("dz","dz","Neden küstünüz ki?","worry","C"),
  ("rz","rz","Bir top yüzünden.","sad","I:bros"),
  ("nr","nr","Meğer topları bu yüzden onarıyormuş. Kimse bir top için küsmesin diye.","sad","I:shelf"),
  ("nr","nr","Telefonu alıp Cemal'in numarasını çeviriyorsun.","neutral","I:dial"),
  ("cm","cm","Alo? Abi, sen misin?","shock","I:call"),
  ("rz","rz","Çay koydum Cemal. Gelir misin?","sad","C")]),
 dict(loc="oda", cast=dict(rz=(640,1), cm=(1010,-1)), lines=[
  ("nr","nr","Bir saat sonra kapı yeniden çalıyor.","neutral","I:cemal"),
  ("cm","cm","Abi, topunu geri getirdim.","sad","C"),
  ("rz","rz","Geç kaldın Cemal! Çay soğudu.","happy","C"),
  ("nr","nr","O akşam iki bardak da doluyor.","happy","I:tea2"),
  ("nr","nr","Ve takvime tek bir kelime yazılıyor.","happy","I:geldi"),
  ("nr","nr","Peki sen bugün kimi arardın?","happy","C",dict(f="rz"))]),
]
