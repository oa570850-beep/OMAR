// ===== فحص أسماء اللاعبين: لا كلمات مسيئة ولا أرقام هواتف ولا روابط =====
// الملف نفسه تستعمله اللعبة (سكربت عادي) والخادم (import)، فلا تختلف القاعدتان. لإضافة كلمة: ضعها في STEM إن كانت ممنوعة داخل أي كلمة، أو في WORD إن كانت ممنوعة وحدها فقط
// nameBad(s): 'num' رقم أو رابط، 'bad' كلمة مسيئة، '' مقبول. القائمة تمنع الشائع، ولا توجد قائمة تمنع كل شيء
globalThis.nameBad = (() => {
  const STEM = `fuck motherf asshole bitch cunt whore slut pussy penis vagina dildo blowjob boob faggot nigger nigga retard bastard wank jerkoff masturbat orgasm rapist porn sexy horny hitler bullshit cocaine xxx
    orospu siktir sikerim sikeyim amcik yarrak yarak pezevenk kahpe ibne aminako aminakoy gavat
    شرموط قحب عاهر منيوك منيك كسامك كسمك طيز ابنالكلب ابنكلب يلعن سكس داعش ديوث متناك معرص نيكني sharmout sharmut kosomak a7ba 9a7b
    putain connard connasse salope encule mierda cabron pendej maricon hijoputa hijodeputa
    scheiss scheiß fotze arschloch hurensohn wichser schlampe ficken caralho buceta arrombad cazzo vaffancul stronz puttan coglion minchia
    хуй хуе хуя пизд блят бляд ебан ебат мудак пидор пидар шлюх гандон залуп дроч blyat pizd
    جنده کسکش کیری حرامزاد مادرچود بہنچود بھوسڑ گانڈ رنڈی چوت
    चूत चोद भोसड गांड गाँड रंडी हरामी लौड़ लंड chutiya madarchod bhenchod behenchod bhosdi gandu
    kontol memek ngentot bangsat jancok bajingan 操你 肏 傻逼 傻屄 婊子 妈的 媽的 他妈 鸡巴 屌 强奸 草泥马 ちんこ ちんぽ まんこ チンコ チンポ マンコ セックス せっくす 死ね きちがい 씨발 시발 씨팔 병신 새끼 좆 보지 자지 섹스 지랄 창녀`;
  const WORD = `ass arse sex rape dick cock tit tits cum shit shitty nazi fag hoe anus anal kkk fuk fck fuq wtf stfu pedo heroin sik amk pust pute puta puto nique merde merda batard verga polla joder hure fick porra foda viado troia culo suka сука бля
    نيك انيك كس زب زبي زبر خرا خره عرص حقير قواد zebi zbi کیر کون کص a7a pepek くそ`;
  // الصورة الواحدة للكلمة: بلا حركات ولا تشكيل ولا أشكال مختلفة للحرف نفسه
  const norm = s => String(s).normalize('NFKC').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\u0640\u064b-\u065f\u0670\p{Cf}]/gu, '').normalize('NFC').replace(/ı/g, 'i').replace(/ى|ی/g, 'ي').replace(/ة|ہ/g, 'ه').replace(/ک/g, 'ك');
  const LEET = { 0: 'o', 1: 'i', 3: 'e', 4: 'a', 5: 's', 7: 't', 8: 'b', '@': 'a', $: 's', '!': 'i' }, leet = s => s.replace(/[0134578@$!]/g, c => LEET[c]);
  const list = s => s.trim().split(/\s+/).map(norm), stems = list(STEM), words = new Set(list(WORD));
  return s => {
    const t = String(s).normalize('NFKC'); if ((t.match(/\p{Nd}/gu) || []).length > 4 || /[@<>]\S*\.|https?:|www\.|\.(?:com|net|org|io|me|co|gg|tv|app)\b/i.test(t)) return 'num'; // أكثر من أربعة أرقام، ولو فصلت بينها حروف
    for (const n of [norm(s), leet(norm(s))]) {
      const all = n.replace(/[^\p{L}\p{M}\p{Nd}]/gu, ''), forms = [all, all.replace(/(.)\1{2,}/gu, '$1$1'), all.replace(/(.)\1+/gu, '$1')];
      if (stems.some(w => forms.some(f => f.includes(w))) || words.has(all) || n.split(/[^\p{L}\p{M}\p{Nd}]+/u).some(w => words.has(w))) return 'bad';
    }
    return '';
  };
})();
