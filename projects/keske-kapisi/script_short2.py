"""Kısa bölüm 2 (dikey): Ya babanla yer değiştirseydin?"""
TITLE = "Ya Babanla Yer Değiştirseydin?"
PAIR = ("bb", "dz")
SCENES = [
 dict(loc="salon", cast=dict(bb=(840,1), dz=(1120,-1)), lines=[
  ("bb","bb","Resim karın doyurmaz! Kaldır şunu.","angry","C"),
  ("dz","dz","Keşke bir gün benim yerimde olsan!","angry","C"),
  ("tk","tk","Keşke mi? Duydum! Yer değiştirin!","happy","I:tokmak",dict(flash=1))]),
 dict(loc="kitchen", cast=dict(bb=(840,1), dz=(1120,-1)), lines=[
  ("bb","dz","Sesim neden bu kadar kalın?","shock","C"),
  ("dz","bb","Dizlerim hiç ağrımıyor!","happy","C"),
  ("dz","bb","Sen işe git, ben okula. Kimseye belli etme!","neutral","M")]),
 dict(loc="office", cast=dict(bb=(820,1), pt=(1150,-1)), lines=[
  ("pt","pt","Kemal! Rapor nerede? Bu gece de eve gitmek yok!","angry","C"),
  ("bb","dz","Babam her gün bunu mu dinliyor?","sad","C"),
  ("bb","dz","Öğle yemeğini atla. Deniz'in boya parası.","shock","I:phone"),
  ("bb","dz","Bunlar benim resimlerim! Hepsini saklamış.","shock","I:drawer")]),
 dict(loc="school", cast=dict(dz=(850,1), cn=(1120,-1)), lines=[
  ("cn","cn","Deniz, yarışmaya neden girmiyorsun?","worry","C"),
  ("dz","bb","Resim karın doyurmaz.","neutral","C"),
  ("cn","cn","Bu babanın lafı. Onu duyunca hep üzülüyorsun.","sad","C"),
  ("dz","bb","Ben ne yaptım böyle?","sad","C")]),
 dict(loc="roof", cast=dict(bb=(840,1), dz=(1120,-1)), lines=[
  ("bb","dz","Baba, sana hiç sormadım. İyi misin?","sad","C"),
  ("dz","bb","Değilim oğlum. Ama bu senin suçun değil. Özür dilerim.","sad","C"),
  ("dz","bb","Seninle gurur duyuyorum.","happy","M"),
  ("tk","tk","İşte, o cümle!","happy","I:tokmak",dict(flash=1))]),
 dict(loc="salon", cast=dict(bb=(840,1), dz=(1120,-1)), lines=[
  ("bb","bb","Hadi oğlum, birlikte çizelim.","happy","C"),
  ("dz","dz","Baba, bu balina değil, patates!","sly","C"),
  ("dz","dz","Sen babana ne söylemek isterdin? Yorumlara yaz, takip etmeyi unutma!","happy","M")]),
]
