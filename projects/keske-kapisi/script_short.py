"""Kısa bölüm (dikey): Ya ablanla yer değiştirseydin?"""
TITLE = "Ya Ablanla Yer Değiştirseydin?"
SCENES = [
 dict(loc="hall", cast=dict(dz=(880,1)), lines=[
  ("dz","dz","Ablamın hayatı çok kolay! Keşke onun yerinde olsam!","angry","C"),
  ("tk","tk","Duydum! Keşke Kapısı açıldı.","happy","C"),
  ("dz","dz","Konuşan bir tokmak mı?","shock","C"),
  ("tk","tk","Tek kural: Gün batımına kadar sen osun, o da sen.","sly","C"),
  ("dz","dz","Harika!","happy","W",dict(flash=1))]),
 dict(loc="salon", cast=dict(el=(850,1), dz=(1120,-1)), lines=[
  ("el","dz","Saçım var! Çok fazla saçım var!","shock","C"),
  ("dz","el","Deniz! Bedenimi hemen geri ver!","angry","C")]),
 dict(loc="kitchen", cast=dict(an=(820,1), el=(1110,-1)), lines=[
  ("an","an","Elif! Bulaşıklar, çamaşırlar, sonra da Deniz'in ödevi!","neutral","C"),
  ("el","dz","Hepsini bugün mü?","shock","C"),
  ("an","an","Her gün yapıyorsun ya kızım.","neutral","M"),
  ("an","an","Bu arada, vazoyu kırdığın için hâlâ cezalısın.","angry","I:vase"),
  ("el","dz","Ama vazoyu ben... yani Deniz kırmıştı!","shock","C"),
  ("an","an","Öyle mi? Sen, ben kırdım, demiştin.","worry","C")]),
 dict(loc="salon", cast=dict(el=(850,1), dz=(1120,-1)), lines=[
  ("el","dz","Suçu benim yerime sen mi üstlendin?","sad","C"),
  ("dz","el","O gün maçın vardı. Ceza alsan gidemezdin.","sad","C"),
  ("el","dz","Anne! Vazoyu Deniz kırdı! Elif dünyanın en iyi ablası!","happy","C"),
  ("tk","tk","Dürüstlük! İşte dönüş bileti.","happy","I:tokmak",dict(flash=1)),
  ("dz","dz","Geri döndüm! Bulaşıklar bende, abla.","happy","C"),
  ("el","el","Bir dakika. Telefonumdan kime mesaj attın?","angry","I:msg"),
  ("dz","dz","Şey... Tokmak! Kapıyı aç!","worry","C"),
  ("el","el","Sen kiminle yer değiştirirdin? Yorumlara yaz, takip etmeyi unutma!","happy","M")]),
]
