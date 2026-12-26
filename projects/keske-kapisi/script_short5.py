"""Kısa bölüm 5 (dikey, 2. tekil şahıs anlatıcı): Ya huysuz komşunun bedeninde uyansaydın?
nr = anlatıcı (ekranda yok; ek: f = kameranın baktığı kişi), rz = Rıza Amca'nın bedenindeki SEN"""
TITLE = "Ya Huysuz Komşunun Bedeninde Uyansaydın?"
SCENES = [
 dict(loc="street", cast=dict(rz=(600,1), dz=(980,-1), cn=(1260,-1)), lines=[
  ("nr","nr","Gözünü açıyorsun. Karşında iki çocuk korkudan donup kalmış.","worry","I:povball"),
  ("dz","dz","Rıza Amca, ne olur topumuzu kesme!","worry","C"),
  ("rz","rz","Rıza Amca mı? Ben mi?","shock","C"),
  ("nr","nr","Kapıdaki isme bakıyorsun. Mahallenin en korkulan adamı.","neutral","I:plate"),
  ("cn","cn","Tam on iki topumuzu aldı. Hepsini kesmiş!","worry","C")]),
 dict(loc="oda", cast=dict(rz=(820,1)), lines=[
  ("nr","nr","Eve giriyorsun. On iki top da orada. Ama hiçbiri kesik değil.","neutral","I:shelf"),
  ("nr","nr","Hepsine yama yapılmış. Birinde küçük bir not var.","neutral","I:patch"),
  ("rz","rz","Tamir ettim. Kapıyı çalarlarsa vereceğim.","sad","I:note"),
  ("nr","nr","Ama kimse o kapıyı çalmamış.","sad","C",dict(f="rz")),
  ("nr","nr","Masada iki çay bardağı duruyor. Biri hep boş kalmış.","sad","I:tea"),
  ("nr","nr","Duvardaki takvimde her güne aynı şey yazılmış.","neutral","I:cal1"),
  ("rz","rz","Kimse gelmedi. Kimse gelmedi. Kimse gelmedi.","sad","I:cal2"),
  ("nr","nr","Tam iki yüz on dört gün boyunca.","sad","I:cal3"),
  ("nr","nr","Meğer bu adam kızgın değilmiş. Sadece çok yalnızmış.","sad","C",dict(f="rz"))]),
 dict(loc="street", cast=dict(rz=(600,1), dz=(980,-1), cn=(1260,-1)), lines=[
  ("nr","nr","On iki topu da kucaklayıp kapıyı açıyorsun.","happy","I:balls"),
  ("dz","dz","Bunlar bizim toplarımız mı?","shock","C"),
  ("rz","rz","Evet! Peki kaleye kim geçiyor? Ben mi?","happy","C"),
  ("cn","cn","Rıza Amca, sen gülebiliyor musun?","shock","C")]),
 dict(loc="oda", cast=dict(rz=(820,1)), lines=[
  ("nr","nr","Gün batarken takvime yeni bir şey yazıyorsun.","happy","I:write"),
  ("nr","nr","Yarın sabah bu bedende o uyanacak. Bakalım bu notu görünce ne yapacak?","neutral","I:dawn"),
  ("nr","nr","Devamı için takip et. Sen hangi komşunun kapısını çalardın?","happy","C",dict(f="rz"))]),
]
