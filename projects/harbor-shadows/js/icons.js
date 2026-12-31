'use strict';
// أيقونات أزرار اللمس: ظلال جنود بيضاء مرسومة هنا، بإطار 64×64
const SIL=(()=>{
  const l=(d,w,c)=>`<path d="${d}" fill="none" stroke="${c||'#fff'}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`,f=(d,c)=>`<path d="${d}" fill="${c||'#fff'}" stroke="none"/>`,
    // خوذة ورأس متجهان إلى اليمين
    head=(x,y,r=0,s=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${f('M-6 1C-6-8 7-8 7 0L4 1L4 5L0 7L-4 5Z')}</g>`,
    rifle=(x,y,r=0,s=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${f('M-13-1L-4-2L12-2L12-.7L23-.7L23 .7L12 .7L10 2L4 2L5.500 8L2 8L.5 2L-2 2L-3 5.500L-5.500 5.500L-4.500 2L-12 4Z')}${f('M0-4.500H6V-2.500H0Z')}</g>`,
    cut=d=>l(d,1.6,'#0b0d0f');
  const bullet=(x,r,k)=>`<g transform="translate(${x} 32) rotate(${r})"><rect x="-4.6" y="-6" width="9.200" height="29" rx="1" fill="url(#bs${k})"/><rect x="-5.400" y="22" width="10.800" height="3.500" rx="1" fill="#c79a45"/><path d="M-4.600-6L-3.600-9H3.600L4.600-6Z" fill="#caa04c"/><path d="M-3.600-9C-3.600-17-1.500-23 0-27C1.500-23 3.600-17 3.600-9Z" fill="url(#bt${k})"/></g>`;
  let n=0;const fire=()=>{const k=n++;return `<defs><linearGradient id="bs${k}"><stop stop-color="#5d6368"/><stop offset=".35" stop-color="#f4f6f7"/><stop offset=".6" stop-color="#9aa1a6"/><stop offset="1" stop-color="#3b4044"/></linearGradient><linearGradient id="bt${k}"><stop stop-color="#7a3d1d"/><stop offset=".4" stop-color="#f0b184"/><stop offset="1" stop-color="#8a4622"/></linearGradient></defs>${bullet(32,45,k)}${bullet(32,-45,k)}`};
  const bust=f('M6 62L13 39Q16 31 25 29L40 29Q46 31 47 38L50 62Z')+l('M21 37L30 45L44 36',7)+l('M42 37L52 33',6)+head(33,18,4,1.55)+rifle(39,30.500,-3,1.05)+cut('M24 32L38 58');
  return{
    get fire(){return fire()},
    ads:l('M32 13a19 19 0 1 0 .01 0',3.4)+l('M32 5v15M32 44v15M5 32h15M44 32h15',3.4)+f('M32 30.300a1.700 1.700 0 1 0 .01 0')+f('M8 8h9L8 17ZM56 8v9L47 8ZM8 56v-9L17 56ZM56 56h-9L56 47Z','#9aa0a4'),
    run:head(41,11,14)+l('M36 23L29 38',11)+l('M37 22L45 31L53 27',5)+l('M33 22L23 25L18 33',5)+l('M30 39L42 43L40 55L45 57',6.5)+l('M28 40L21 49L9 48L7 52',6.5)+f('M22 17L30 15L28 33L20 32Z')+cut('M31 17L27 33'),
    jump:head(40,10,10)+l('M36 21L30 36',11)+l('M38 22L48 27L54 18',5)+l('M33 21L22 21L15 13',5)+l('M32 37L46 38L45 51L50 53',6.5)+l('M29 38L21 47L11 44L7 47',6.5)+f('M23 15L31 14L28 31L20 30Z')+cut('M32 16L27 31')+l('M50 47L55 42L60 47M50 54L55 49L60 54',2.6,'#9aa0a4'),
    crouch:head(33,13,2,1.05)+l('M29 25L25 41',12)+l('M31 26L40 32L45 24',5)+l('M27 43L42 41L43 57L49 57',7)+l('M24 43L25 57L12 57',7)+rifle(41,22.500,0,.95)+cut('M24 47L38 45'),
    prone:head(39,25,8)+l('M36 36L20 42',11)+l('M20 42L4 45',6.500)+l('M21 45L10 53L3 53',6.500)+l('M38 36L43 46L51 38',5)+rifle(45,33.500,0,.8)+cut('M22 37L25 46'),
    leanL:`<g transform="translate(66 3) scale(-1 1) rotate(20 32 60)">${bust}</g>`,leanR:`<g transform="translate(-2 3) rotate(20 32 60)">${bust}</g>`,
    reload:l('M12 21A23 23 0 0 1 50 18M52 43A23 23 0 0 1 14 46',3.200)+f('M54 10L53 23L42 17ZM10 54L11 41L22 47Z')+[20,32,44].map(x=>f(`M${x-4} 44V28C${x-4} 23 ${x-1.500} 20 ${x} 18C${x+1.500} 20 ${x+4} 23 ${x+4} 28V44Z`)+cut(`M${x-4} 39H${x+4}`)).join(''),
    swap:rifle(30,20,-12,1.15)+`<g transform="translate(64 0) scale(-1 1)">${rifle(30,42,-12,1.15)}</g>`+l('M10 30L16 34L10 38M54 26L48 30L54 34',2.8,'#f2cf2e'),
    nade:f('M32 22C47 22 49 34 48 41C47 53 40 59 32 59S17 53 16 41C15 34 17 22 32 22Z')+f('M26 12H39V21H26Z')+l('M39 12L50 17L52 30',4)+l('M22 9a5 5 0 1 0 .01 0',2.600)+cut('M17 34H47M16 45H48M26 23V58M38 23V58'),
    knife:f('M57 6C59 20 48 33 35 42L27 34C38 24 47 14 57 6Z')+l('M22 32L36 46',4.500)+l('M25 41L10 56',8)+cut('M19 45L22 48M14 50L17 53')
  }})();
