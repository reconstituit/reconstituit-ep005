"""Sursa unică a scenariului ep. 005 (evadarea cu AN-2, 3 iulie 1980): capitol | vorbitor | text | ce se mișcă. N narator; B un bărbat din avion; A Aurel.
python3 scripts/scenariu.py -> voice/lines.json, plans/scenariu.md, ../reconstituit-core/voices/ep005/lines.json"""
import json,pathlib,re
C={"a":"Cinci scaune","b":"Șase familii","c":"Benzina","d":"Două noaptea","e":"A patra oară","f":"Sub copaci","g":"Harta se termină","h":"Porumbul","i":"Piratul","j":"Mai departe"}
S="""
a|N|Trei iulie, o mie nouă sute optzeci. Un câmp de lângă Arad.|zorii; roua; o elice nemișcată
a|N|În avionul ăsta sunt cinci scaune. Urcă douăzeci de oameni.|siluete urcă pe rând pe ușa mică
a|N|Zece sunt copii și adolescenți. Cel mai mic n-are doi ani.|o mână mare trage o mână mică
a|N|Motorul pornește. Și se oprește.|elicea se rotește, tușește, stă
a|N|Încă o dată. Se oprește iar.|fum alb peste iarbă
a|N|În spatele lor, mașinile rămase în câmp. Drum înapoi nu mai e.|două Dacii goale, cu portierele închise
a|N|Cu cinci ore mai devreme, cineva sunase la miliție. Știa tot.|un receptor ridicat în întuneric
a|N|Asta e povestea unui zbor care n-avea voie să se ridice mai sus de un copac.|avionul trece razant; TITLU
b|N|Pilotul e Aurel Popescu. Douăzeci și șapte de ani. Meseria lui: stropește culturile.|avionul lasă o dâră albă peste lan
b|N|Avionul e un Antonov doi. Greoi, sovietic, cu două rânduri de aripi. Dar zboară încet, jos, și aterizează aproape oriunde.|modelul se construiește piesă cu piesă
b|N|Optsprezece metri de la un vârf de aripă la celălalt. Un singur motor, de o mie de cai. Austriecii aveau să-i spună „bombardierul de sfeclă”.|linii de cotă se desenează pe avion
b|N|Soția lui, Maria, are frați. Iar frații ei vor să plece din țară.|o masă de familie, siluete, o hartă sub farfurie
b|N|În România lui Ceaușescu, granița se trece cu aprobare. Sau nu se trece.|sârma, turnul, reflectorul
b|N|La început, Aurel spune nu. Dacă se află, își pierde slujba.|cana se oprește la jumătatea drumului
b|N|Apoi spune da. Cu o singură înțelegere: pleacă toți cei care vor.|mâinile se strâng peste masă
b|N|Mai rămâne drumul. Patru sute de kilometri. Peste toată Ungaria, care e tot țară comunistă.|harta: traseul pornește din Arad și se întinde spre vest
b|N|În februarie, planul e gata. Îl știu șase familii. Timp de cinci luni, nimeni nu scoate un cuvânt.|calendarul, foaie cu foaie
b|N|Aproape nimeni.|o perdea se mișcă la geamul vecin
c|N|Problema nu e curajul. E benzina.|acul indicatorului tremură
c|N|Primește cam cinci sute de litri pe zi. Până în Austria îi trebuie peste șase sute cincizeci.|două butoaie; al doilea nu se umple
c|N|Nu poate cere mai mult. Cineva ar întreba pentru ce.|un registru se închide
c|N|Pe doi iulie, are noroc. Îl trimit să lucreze mai departe de bază. Și, pentru asta, primește mai multă benzină.|furtunul se umple, curge
c|N|În seara aceea umple rezervoarele. Și dă de veste: mâine.|un bec se stinge, apoi al doilea, apoi al treilea
c|N|Fiecare are voie o singură geantă. Tu ce ai pune în ea?|genți deschise pe un pat; o mână alege, pune la loc
c|N|O viață întreagă rămâne în dulapuri.|o cheie se întoarce în ușă
d|N|E două noaptea. La Reșița, un vecin ridică telefonul.|discul telefonului se întoarce
d|N|Spune miliției că familia de alături pregătește o fugă.|umbra lui pe perete
d|N|Îl trimit la ofițerul de serviciu. Pe la trei, repetă totul acolo.|pași pe un coridor gol
d|N|Ofițerul sună la Securitate. I se răspunde că se iau măsuri.|al doilea telefon sună, cineva ridică
d|N|Nu se ia niciuna.|receptorul stă în furcă, ceasul merge
d|N|Pe câmpul de lângă Arad, nimeni nu știe de telefonul ăsta.|farurile unei mașini se sting lângă avion
d|N|Între ei și închisoare e doar un ofițer care n-a ridicat încă receptorul a doua oară.|receptorul, aproape, nemișcat
d|N|O spune chiar dosarul Securității. Când a venit șeful la birou, avionul era deja plecat.|dosarul se deschide; umbra avionului trece peste el
e|N|Șase și cincizeci și cinci. Motorul s-a înecat de trei ori. A patra oară, prinde.|elicea devine cerc
e|N|Cinci stau pe scaune. Ceilalți, pe podea și pe bagaje. Copiii mici, în brațe.|secțiune prin avion: 20 de siluete
e|N|Avionul era făcut pentru paisprezece.|suspensiile se lasă
e|N|Dacă nu se ridică de la prima încercare, a doua nu mai există.|roțile sar peste brazde, capătul câmpului se apropie
e|N|Roțile se desprind.|umbra se desparte de roți
f|N|Radarul vede ce zboară sus. Așa că Aurel zboară jos. Foarte jos.|fasciculul radarului trece pe deasupra
f|N|Cinci metri. Zece. Cât un bloc cu trei etaje.|un bloc crește lângă avion, ca măsură
f|N|La înălțimea asta, un stâlp poate să te oprească.|un stâlp trece pe lângă aripă
f|N|Granița rămâne în urmă. Nimeni nu trage.|sârma trece pe sub roți
f|N|Dar grănicerii unguri l-au văzut. Notează direcția: Budapesta.|un creion scrie, avionul se micșorează în binoclu
f|N|Și totuși, jos, pe câmp, oamenii ridică mâna și îl salută. Avioane la fel stropesc și la ei.|siluete care fac cu mâna
f|N|Din avion, copiii le răspund.|mâini mici la geam
f|N|Ăsta era tot planul lui. Să nu se ascundă. Să pară la muncă.|avionul trece peste un tractor, tractoristul nici nu ridică ochii
g|N|Înăuntru miroase a chimicale. Copiilor li se face rău.|sticla aburită, o mamă ține un cap la piept
g|N|Cei mari se uită pe geam, la pământul care fuge la câțiva metri sub ei.|lanul curge pe sub geam
g|N|Începe o ploaie măruntă. Dacă se întețește, pilotul nu mai vede stâlpii.|picături aleargă pe parbriz
g|N|Se oprește.|cerul se deschide
g|N|Harta lui Aurel ajunge doar până la Balaton. De acolo, se descurcă singuri.|harta se termină, degetul se oprește
g|N|Un deal nu se poate ocoli. Trebuie să urce. Pentru câteva clipe, radarul îl poate vedea.|avionul urcă, fasciculul îl atinge
g|N|Apoi, lângă lac, apare un elicopter.|un punct care crește
g|N|Se apropie. Tot mai mult.|palele taie lumina
g|N|Și se întoarce din drum. Era unul de salvare.|elicopterul virează, crucea se vede
h|N|Trec și a doua graniță. Acum trebuie doar să coboare.|dealuri verzi, un clopot
h|N|Nu au unde. Se învârt aproape o oră deasupra Austriei.|cercuri pe hartă
h|N|Maria avea să povestească planul: să coboare pe un câmp retras, să mănânce ceva și abia apoi să ceară azil.|un coș cu pâine, legat, pe podeaua avionului
h|N|Numai că, după atâtea ture peste sat, îi văzuse toată lumea.|un copil arată spre cer; o mașină de poliție pornește
h|N|Acul benzinei se lasă spre zero.|acul atinge marginea
h|N|Trece încoace și încolo. O dată, chiar pe sub cablurile de înaltă tensiune.|cablurile trec peste cabină
h|N|Primarul satului avea să spună că ultimele minute au fost cele mai rele.|oameni ies din case, privesc în sus
h|N|Vede o fâșie de iarbă, între lanuri de porumb. E udă.|picături pe fire, roata coboară
h|N|Roțile ating. Avionul alunecă, intră în porumb și aproape se răstoarnă.|tulpinile se culcă, coada se ridică și cade
h|N|Apoi, liniște.|o frunză de porumb cade pe aripă
h|N|Țăranii aleargă spre avion. Dinăuntru, un bărbat întreabă:|ușa se crapă
h|B|[anxious, out of breath] Suntem în Austria?|o față în umbră
h|N|Erau.|soarele intră în cabină
h|N|Douăzeci de oameni coboară în porumb. Istoviți, dar bine.|coboară unul câte unul
h|N|Fermierul a povestit că au scos o sticlă și au sărbătorit. Satul le-a dat copiilor de mâncare, la han.|o sticlă trece din mână în mână
h|N|Mai târziu, Aurel e întrebat de ce a plecat. Răspunde cu un cuvânt.|un microfon, el din spate
h|A|[calm, quiet, certain] Libertate.|vântul prin porumb
h|N|Una dintre familii dă un telefon în România. Unor vecini, prieteni buni. Să le spună că au ajuns cu bine.|o cabină telefonică luminată, noaptea; disc care se întoarce
h|N|Erau chiar vecinii care sunaseră la miliție.|același receptor din noaptea fugii, același perete
i|N|La București, povestea lor primește alt nume. Acțiunea „Piratul”.|ștampila cade pe un dosar
i|N|Securitatea îi vrea înapoi. Ambasadorul cere extrădarea.|o mapă trece dintr-o mână în alta
i|N|În presa din Vest se scrie despre ei în toată lumea. La Washington, la Viena, la Londra.|ziare care cad unul peste altul
i|N|Austria îl judecă pe pilot. Fiindcă a luat avionul fără voie: trei luni, cu suspendare.|ciocănelul cade ușor
i|N|Dar cancelarul Bruno Kreisky refuză să-i dea înapoi.|mapa se întoarce pe masă
i|N|În România, sunt condamnați în lipsă. În jur de douăzeci de ani fiecare.|scaune goale într-o sală
i|N|Rudelor rămase le scotocesc casele. Le opresc scrisorile. Le iau fotografiile de familie: o sută douăzeci și una.|fotografii care cad într-o cutie
i|N|Una dintre scrisori e a unui adolescent din avion. Scria acasă cum e dincolo. A rămas în arhiva Securității.|plicul se deschide cu abur
i|N|Iar unul dintre frați zburase doar cu cei doi copii. Soția lui rămăsese acasă.|două farfurii, un scaun gol
j|N|În octombrie, pleacă toți în Australia.|un avion mare, seara
j|N|Aurel zboară mai departe. Tot jos. Tot deasupra câmpurilor.|un avion de stropit peste un lan galben
j|N|Pe șase noiembrie, o mie nouă sute optzeci și șase, avionul lui se prăbușește lângă Ballarat. Avea treizeci și trei de ani.|umbra avionului se oprește pe iarbă
j|N|Instructorul lui n-a crezut că a fost un accident. Noi n-am găsit nicio dovadă că a fost altceva.|un caiet de zbor se închide
j|N|Dosarul arată însă că Securitatea îl urmărise până acolo.|o foaie cu un punct pe harta Australiei
j|N|Avionul cu care fugiseră s-a întors în România. Vreo șaptezeci de oameni l-au împins afară din porumb.|oameni împing aripile
j|N|S-a întors gol.|scaunele goale, o jucărie pe podea
j|N|Nouă ani mai târziu, granița s-a deschis. Din 2007, drumul acela se face cu buletinul.|bariera ridicată, mașini care trec fără să oprească
j|N|Cinci scaune. Douăzeci de oameni. Și un singur drum, mai jos decât copacii.|avionul trece razant peste cameră, spre soare
"""
def rows():
    n={}
    for r in S.strip().split("\n"):
        c,v,t,m=r.split("|"); n[c]=n.get(c,0)+1; yield dict(id=f"e5{c}{n[c]:02d}",cap=C[c],cine=v,text=t,misca=m)
V=dict(B="5asM3ZxsegvXfXI5vqKQ",A="jZnpFkNYb90WJdOz4bBb")
if __name__=="__main__":
    L=list(rows()); r=pathlib.Path(__file__).resolve().parents[1]; (r/"voice").mkdir(exist_ok=True); (r/"plans").mkdir(exist_ok=True); (r/"voice/lines.json").write_text(json.dumps(L,ensure_ascii=False,indent=1)); o=["# Scenariul ep. 005 (generat din `scripts/scenariu.py`)"]; p=None
    for l in L:
        if l["cap"]!=p: p=l["cap"]; o.append(f"\n## {p}")
        o.append(f"- `{l['id']}` {l['text']}\n  _{l['misca']}_")
    (r/"plans/scenariu.md").write_text("\n".join(o)+"\n"); q=r.parent/"reconstituit-core/voices/ep005"; q.mkdir(exist_ok=True); (q/"lines.json").write_text(json.dumps([dict(id=l["id"],text=l["text"],**({"voice":V[l["cine"]]} if l["cine"]!="N" else {})) for l in L],ensure_ascii=False,indent=1)); w=sum(len(re.findall(r"\w+",l["text"])) for l in L); print(len(L),"replici",w,"cuvinte",sum(len(l["text"]) for l in L),"caractere ~%.1f min"%(w/150+len(L)*.55/60))
