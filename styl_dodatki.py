CSS3 = r'''
/* formularz zapytania: bez ramki przerywanej (na telefonie nachodzila na pola) */
.plan form::before,.rez::before{content:none!important;display:none!important}
/* menu: oferta z podpunktem, panele dwukolumnowe */
.menu .pod a.podl{padding:4px 14px 9px 30px;font-weight:600;font-size:.92rem;color:var(--mut)}
.menu .pod a.podl::before{content:"";display:inline-block;width:10px;border-top:2px dashed var(--red);margin:0 8px 4px -18px;vertical-align:middle}
.menu .pod.k2{grid-template-columns:260px 280px}
.menu .pod.k1{min-width:330px}
@media (max-width:1240px){.menu .pod.k2,.menu .pod.k1{min-width:0}}
/* tekst przeniesiony z obecnej strony */
.tresc{max-width:78ch}
.tresc p{color:#33363c;margin:0 0 16px;font-size:clamp(16.5px,.95vw,19px);line-height:1.65}
.tresc p:last-child{margin-bottom:0}
.tresc ul{margin:0 0 16px;padding-left:22px;color:#33363c}
.tresc li{margin:6px 0}
.tresc h3{font-size:clamp(21px,1.4vw,26px);margin:26px 0 10px}
.sek-h{font-size:clamp(28px,2.4vw,46px);margin-bottom:clamp(18px,2vw,28px)}
/* kafle ze zdjeciem */
.kafle{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--gap)}
.kafle.trzy{grid-template-columns:repeat(3,minmax(0,1fr))}
.kafle .kar img{aspect-ratio:4/3}
.kafle .metka{position:static;margin:-34px 12px 12px;padding:14px 16px 16px}
.kafle .kar{background:var(--g)}
.sek.szary .kafle .kar{background:#fff}
.kafle .metka i{display:block;font-style:normal;font-weight:700;color:var(--red);font-size:.9rem;margin-top:8px}
@media (max-width:1100px){.kafle,.kafle.trzy{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.kafle,.kafle.trzy{grid-template-columns:1fr}}
/* kafel bez linku (opis kierunku) */
.kafle div.kar{cursor:default}
.kafle div.kar:hover img{transform:none}
/* galeria zdjec z wyjazdow */
.galx{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.galx a{display:block;overflow:hidden;border-radius:3px;cursor:zoom-in;background:var(--g)}
.galx img{width:100%;aspect-ratio:4/3;object-fit:cover;transition:transform .5s}
.galx a:hover img{transform:scale(1.04)}
@media (max-width:900px){.galx{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:560px){.galx{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}}
/* lista ofert (programow) */
.oflista{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gap)}
@media (max-width:1100px){.oflista{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.oflista{grid-template-columns:1fr}.oflista .of{display:flex}.oflista .of .im{margin:0;border-radius:0}.oflista .of img{aspect-ratio:3/2}.oflista .of .tg{display:block}.oflista .of .tr{padding:18px 18px 20px}}
/* program dzien po dniu z numerem z PDF */
.dni li[data-n]::before{content:"Dzień " attr(data-n)}
.dni li.uw{display:block;color:var(--mut);font-size:.95rem}
.dni li.uw::before{content:none}
.ofg .blok-p p{color:#33363c;margin:0 0 12px}
.ofg .blok-p .punkty{color:#33363c}
.pobierz{display:flex;flex-wrap:wrap;gap:12px;margin-top:clamp(32px,3vw,48px);padding-top:clamp(22px,2vw,30px);border-top:1px solid var(--line)}
.pobierz a{display:inline-flex;align-items:center;gap:10px;font-weight:700;text-decoration:none;color:var(--red);border:1.5px solid var(--red);border-radius:3px;padding:12px 18px;min-height:48px}
.pobierz a span{font-size:.8rem;background:var(--red);color:#fff;border-radius:2px;padding:3px 6px}
.pobierz a:hover{background:var(--red);color:#fff}
.pobierz a:hover span{background:#fff;color:var(--red)}
.fakt-o .btn+.btn{margin-top:12px}
.btn.jas{background:#fff;color:var(--red);box-shadow:inset 0 0 0 2px var(--red)}
.btn.jas::before{display:none}
.btn.jas:hover{background:var(--g)}
/* formularz rezerwacji */
.rez{max-width:980px}
.rez fieldset{background:#fff;border-radius:3px;padding:clamp(20px,2vw,32px);margin:0 0 18px;box-shadow:0 0 0 1px var(--line)}
.sek.szary .rez fieldset{box-shadow:none}
.rez legend{float:left;width:100%;font-size:clamp(20px,1.3vw,24px);font-weight:800;margin:0 0 16px}
.rez legend+*{clear:both}
.rez .pola{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 18px}
.rez .pola.trzy{grid-template-columns:repeat(3,minmax(0,1fr))}
.rez .cale{grid-column:1/-1}
.rez label{display:block;font-weight:600;margin-bottom:6px}
.rez input:not([type=checkbox]):not([type=radio]),.rez select,.rez textarea{width:100%}
.rez .ucz{border-top:1px dashed var(--line);padding-top:16px;margin-top:16px}
.rez .ucz:first-of-type{border-top:0;padding-top:0;margin-top:0}
.rez .ucz h3{font-size:1.05rem;margin-bottom:10px;color:var(--red)}
.rez .opc label{display:flex;gap:10px;align-items:flex-start;font-weight:500;margin:10px 0}
.rez .opc input{margin-top:5px;flex:none;width:18px;height:18px}
.rez .zg{display:flex;gap:12px;align-items:flex-start;font-weight:500;margin:12px 0;line-height:1.5}
.rez .zg input{margin-top:4px;flex:none;width:20px;height:20px}
.rez .info{color:var(--mut);font-size:.95rem;margin-top:10px}
.rez .dodaj{margin-top:16px}
.rez [aria-invalid=true]{border-color:var(--red)!important;box-shadow:0 0 0 2px #f6c9cf}
.rez .ok{margin-top:16px;background:#eef7ef;border-radius:3px;padding:16px 18px;font-weight:600}
.rez .podsum{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 16px;margin:0}
.rez .podsum dt{color:var(--mut)}
.rez .podsum dd{margin:0;font-weight:700}
@media (max-width:700px){.rez .pola,.rez .pola.trzy{grid-template-columns:1fr}.rez .btn{width:100%}}
/* konto w kontakcie */
.dane li.konto div{font-weight:700;letter-spacing:.02em}
'''
