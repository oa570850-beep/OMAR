import { App } from '@capacitor/app';
import { Capacitor } from '@capacitor/core';
// العودة من المتصفح بعد الدخول بالحساب
App.addListener('appUrlOpen', ({ url }) => window.accBack?.(url)); App.getLaunchUrl().then(r => r?.url && window.accBack?.(r.url)).catch(() => { });
// زر الرجوع في أندرويد: يغلق النافذة المفتوحة، وإلا يخرج إلى الشاشة الرئيسية
const el = id => document.getElementById(id), open = id => el(id) && !el(id).hidden;
if (Capacitor.getPlatform() === 'android') App.addListener('backButton', () => {
  if (open('langs')) return void (el('langs').hidden = true);
  if (open('cMenu')) return void (el('cMenu').hidden = true);
  if (open('chat')) return el('cX').click();
  if (open('visit') && !open('net')) return el('vX').click();
  if (open('acc')) return el('aX').click();
  if (open('sets')) return el('sX').click();
  if (open('nameDlg')) return void (el('nameDlg').hidden = true);
  if (open('cheer')) return el('chOk').click();
  for (const id of ['shop', 'album']) if (open(id)) return el(id).querySelector('[data-close]').click();
  if (open('cureMenu')) return el('cmX').click();
  if (open('clinic')) return el('clX').click();
  if (open('net')) return el('nX').click();
  if (open('play')) return el('bPause').click();
  if (open('actX')) return el('actX').click();
  App.minimizeApp();
});
