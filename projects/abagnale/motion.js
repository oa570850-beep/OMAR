// مؤثرات ريلز فرانك، مرتبطة بتوقيت الحوار في subs.ass.
// اللغة الحركية: دخول back.out(1.5) في 0.4 ث، خروج power2.in في 0.4 ث. لحظة الإبهار الوحيدة: ختم «قُبض عليه».
window.motion = {
  titleShift: { 3: -40 }, // كي لا تغطي اللوحة الطائرة
  css: `
.tag{padding:0 40px;border-radius:20px;border:5px solid #14181f;background:#fffaf0;color:#14181f;white-space:nowrap;position:relative}
.stamp{padding:0 44px;border:12px solid #d3202f;border-radius:24px;color:#d3202f;background:#fffaf0ee;white-space:nowrap}
.ticket{width:640px;height:250px;background:#fffaf0;border:5px solid #14181f;border-radius:26px;display:flex;overflow:hidden;color:#14181f}
.ticket .main{flex:1;padding:18px 34px;font-size:44px;line-height:1.6}.ticket .main b{display:block;font-size:74px;line-height:1.5;color:#d3202f}
.ticket .stub{width:170px;background:#ffd778;border-right:6px dashed #14181f;display:grid;place-items:center}
.cal{width:300px;height:270px;background:#fffaf0;border:5px solid #14181f;border-radius:24px;overflow:hidden;text-align:center;position:relative}
.cal .top{background:#d3202f;height:64px}.cal .m{position:absolute;inset:72px 0 0;font-size:62px;line-height:1.35;visibility:hidden}
.cal .m small{display:block;font-size:44px;line-height:1.4;color:#d3202f}
.strike{position:absolute;right:20px;left:20px;top:50%;height:12px;border-radius:6px;background:#d3202f}`,
  build(tl, add) {
    const IN = { duration: 0.4, ease: 'back.out(1.5)' }, OUT = { duration: 0.4, ease: 'power2.in', autoAlpha: 0 };
    const at = (e, x, y) => gsap.set(e, { left: x, top: y, xPercent: -50, yPercent: -50 });
    const hits = [];
    const stamp = (text, size, x, y, rot, t, end) => {
      const e = add(`<div class="stamp" style="font-size:${size}px">${text}</div>`);
      at(e, x, y);
      tl.set(e, { autoAlpha: 1 }, t)
        .fromTo(e, { scale: 2.6, rotation: rot - 10, opacity: 0 }, { scale: 1, rotation: rot, opacity: 1, duration: 0.2, ease: 'power2.in' }, t)
        .to(e, { ...OUT, scale: 0.9 }, end - 0.4);
      hits.push(t + 0.2);
    };

    // «وسافر مجانًا إلى عشرات المدن»
    const ticket = add('<div class="ticket"><div class="main">تذكرة سفر<b>مجانًا</b></div><div class="stub"><svg width="110" height="110" viewBox="0 0 24 24" fill="#14181f"><path d="M2 14.5V12.6L10 8V3.5a1.5 1.5 0 0 1 3 0V8l8 4.6v1.9l-8-2.5v5l2.2 1.7V20l-3.7-1-3.7 1v-1.3L10 17v-5z"/></svg></div></div>');
    at(ticket, 540, 1560);
    tl.set(ticket, { autoAlpha: 1 }, 26.3)
      .fromTo(ticket, { x: 900, rotation: 14 }, { x: 0, rotation: -4, ...IN }, 26.3)
      .to(ticket, { ...OUT, x: -900 }, 29.3);

    // الموظف يقبل الشيك: «بكلّ سرور يا كابتن»
    stamp('شيك مزيّف', 62, 540, 790, -8, 35.7, 37.85);

    // «اسمٌ جديدٌ كلَّ شهر»
    const cal = add('<div class="cal"><div class="top"></div>' + ['يناير', 'فبراير', 'مارس'].map((m, i) => `<div class="m">${m}<small>اسم ${'١٢٣'[i]}</small></div>`).join('') + '</div>');
    at(cal, 860, 1560);
    tl.set(cal, { autoAlpha: 1 }, 38.5).fromTo(cal, { scale: 0 }, { scale: 1, ...IN }, 38.5);
    cal.querySelectorAll('.m').forEach((m, i) => {
      const t = 38.5 + i * 0.8;
      tl.set(m, { autoAlpha: 1 }, t);
      if (i) tl.fromTo(m, { y: -70 }, { y: 0, ...IN }, t);
      if (i < 2) tl.set(m, { autoAlpha: 0 }, t + 0.8);
    });
    tl.to(cal, { ...OUT, scale: 0.9 }, 41.8);

    // لحظة الإبهار: بعد «انتهت اللعبة يا فرانك»
    stamp('قُبض عليه', 120, 540, 480, -7, 52.2, 54.9);

    // «من محتالٍ إلى خبير!»
    const bad = add('<div class="tag">محتال<div class="strike"></div></div>');
    const good = add('<div class="tag" style="background:#ffd778">خبير</div>');
    at(bad, 850, 1050); at(good, 230, 1050);
    tl.set(bad, { autoAlpha: 1 }, 59.2).fromTo(bad, { scale: 0 }, { scale: 1, ...IN }, 59.2)
      .fromTo(bad.querySelector('.strike'), { scaleX: 0, transformOrigin: '100% 50%' }, { scaleX: 1, duration: 0.2, ease: 'power2.in' }, 60.1)
      .set(good, { autoAlpha: 1 }, 60.3).fromTo(good, { scale: 0 }, { scale: 1, ...IN }, 60.3)
      .to([bad, good], { ...OUT, scale: 0.9 }, 62.2);
    return hits;
  },
};
