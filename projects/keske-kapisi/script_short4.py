"""Kısa bölüm 4 (dikey): Ya kedin konuşsaydı?  (ps = Paşa, evin kedisi)"""
TITLE = "Ya Kedin Konuşsaydı?"
SCENES = [
 dict(loc="hall", cast=dict(dz=(640,1), ps=(905,-1)), lines=[
  ("dz","dz","Paşa, keşke konuşabilsen!","happy","C"),
  ("tk","tk","Duydum! Keşke Kapısı açıldı.","happy","C"),
  ("ps","ps","Nihayet! On yıldır susuyorum.","sly","C"),
  ("dz","dz","Paşa! Sen konuşuyorsun!","shock","C"),
  ("ps","ps","Evet. Önce şu mama konusunu konuşalım.","angry","C")]),
 dict(loc="salon", cast=dict(bb=(640,1), ps=(900,1), el=(1150,-1), dz=(1400,-1)), lines=[
  ("bb","bb","Benim baklavamı kim yedi?","angry","C"),
  ("ps","ps","Elif yedi. Gece yarısı. Pijamayla.","sly","C"),
  ("el","el","Paşa! Hani arkadaştık?","shock","C"),
  ("ps","ps","Kemal Bey de kirli çoraplarını koltuğun altına saklıyor.","sly","C"),
  ("el","el","Baba, iğrenç!","angry","C"),
  ("bb","bb","Bu kediyi kim konuşturdu?","worry","C"),
  ("ps","ps","Daha bitmedi. Deniz'in karnesi var bir de.","sly","C"),
  ("dz","dz","Paşa, sus! Ne olur sus!","shock","C")]),
 dict(loc="roof", cast=dict(dz=(840,1), ps=(1110,-1)), lines=[
  ("dz","dz","Neden herkesin sırrını söyledin?","sad","C"),
  ("ps","ps","Çünkü siz birbirinize hiçbir şey anlatmıyorsunuz. Hepinizi ben dinliyorum.","neutral","C"),
  ("ps","ps","Ağladığın geceler yanına hep ben geldim.","sad","C"),
  ("dz","dz","Biliyorum. Sen benim en iyi arkadaşımsın.","sad","C"),
  ("ps","ps","Sen de benim. Ama bunu kimseye söyleme.","happy","M")]),
 dict(loc="kitchen", cast=dict(el=(640,1), ps=(900,1), dz=(1160,-1)), lines=[
  ("dz","dz","Günaydın Paşa! Hadi, konuş!","happy","C"),
  ("ps","ps","Miyav.","neutral","C"),
  ("el","el","Oh, sırlarım artık güvende!","happy","C"),
  ("ps","ps","Ben olsam o kadar emin olmazdım.","sly","C"),
  ("dz","dz","Senin kedin konuşsa ne anlatırdı? Yorumlara yaz, takip etmeyi unutma!","happy","M")]),
]
