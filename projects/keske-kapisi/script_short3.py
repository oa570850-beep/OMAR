"""Kısa bölüm 3 (dikey): Ya herkes düşünceni duysaydı?  (beden değiştirme yok; think=1 iç ses)"""
TITLE = "Ya Herkes Düşünceni Duysaydı?"
SCENES = [
 dict(loc="hall", cast=dict(dz=(880,1)), lines=[
  ("dz","dz","Keşke herkesin ne düşündüğünü duysam!","angry","C"),
  ("tk","tk","Duydum! Ama kapı bugün biraz bozuk.","sly","C"),
  ("dz","dz","Nasıl bozuk?","worry","C"),
  ("tk","tk","Sen onları değil, herkes seni duyacak!","happy","C",dict(vanish=1))]),
 dict(loc="school", cast=dict(og=(840,1), dz=(1120,-1)), lines=[
  ("og","og","Günaydın Deniz. Ödevini yaptın mı?","neutral","C"),
  ("dz","dz","Tabii öğretmenim!","happy","C"),
  ("dz","dz","Yapmadım. Köpek yedi desem? Ama köpeğimiz yok ki!","worry","C",dict(think=1)),
  ("og","og","Köpeğiniz yok mu?","shock","C"),
  ("dz","dz","Ama ben bunu içimden söyledim!","shock","C"),
  ("dz","dz","Eyvah! Saçındaki topuz da tıpkı soğana benziyor.","sly","M",dict(think=1)),
  ("og","og","Soğan mı?","angry","C")]),
 dict(loc="street", cast=dict(dz=(850,1), cn=(1120,-1)), lines=[
  ("cn","cn","Deniz, seni ben de duyuyorum.","worry","C"),
  ("dz","dz","Sakın topu düşünme! Can'ın topunu ben patlattım.","worry","C",dict(think=1)),
  ("cn","cn","Topumu sen mi patlattın?","shock","C"),
  ("dz","dz","Çok utanıyorum. Can benim en iyi arkadaşım. Onu kaybetmek istemiyorum.","sad","C",dict(think=1)),
  ("cn","cn","Ben de seni kaybetmek istemiyorum. Topu unut!","happy","C"),
  ("dz","dz","Özür dilerim. Bunu sesli söylemeliydim.","sad","C"),
  ("tk","tk","İşte bu! Kapı tamir oldu.","happy","I:tokmak")]),
 dict(loc="salon", cast=dict(el=(850,1), dz=(1120,-1)), lines=[
  ("el","el","Deniz, son kurabiyeyi kim yedi?","angry","C"),
  ("dz","dz","Hiç bilmiyorum, abla.","sly","C"),
  ("dz","dz","Ben yedim. Oh, artık beni duymuyor!","happy","C",dict(think=1)),
  ("el","el","Kapı hâlâ biraz bozuk, Deniz!","sly","C"),
  ("dz","dz","Hangi düşünceni kimse duymasın isterdin? Yorumlara yaz, takip etmeyi unutma!","happy","M")]),
]
