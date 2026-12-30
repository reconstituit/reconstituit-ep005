"""Planul de cadre al ep. 005 (evadarea cu AN-2). Sintaxa: core/montaj/dsl.py, tl.py."""
import dsl,re
T="""
a01 | m_an2_porn*0.2; a06_masini@un~right!fog
a02 | m_an2_constr*0.3; a02_urca@urcă~in!fog
a03 | a03_mana; e03_brate@cel~in!dust
a04 | m_an2_porn*2.6
a05 | m_an2_porn*4.4; g:incercari+1.2
a06 | a06_masini~in!fog; a02_urca@drum~right*2.6!fog
a07 | a07_receptor
a08 | m_an2_razant*0.2; m_an2_cabluri+3.4*0.4
b01 | b01_pilot; m_an2_porumb@meseria*0.1
b02 | m_an2_constr*0.2; m_an2_constr+3.2*3.6; m_an2_jos@dar*0.6
b03 | g:cote; m_an2_constr+3.0*3.4; g:sfecla@austriecii
b04 | b04_masa; b04_masa@iar~in*2.4
b05 | b05_granita; b05_granita@sau~in*2.0
b06 | b06_cana; b06_cana@dacă~in*2.2
b07 | b07_maini; b07_maini@pleacă~in*2.4
b08 | g:traseu; g:traseu2@peste
b09 | b09_calendar; b04_masa@timp~right*3.0
b10 | b10_perdea~in
c01 | c01_ac; c01_ac+1.5~in*2.6
c02 | c02_butoaie; g:litri@până
c03 | c03_registru
c04 | b01_pilot~left*3.6; c04_furtun@și
c05 | c05_becuri
c06 | c06_genti; c06_genti@tu~in*2.8
c07 | c07_cheie
d01 | g:ora2; d01_disc@la
d02 | d02_umbra~in
d03 | d04_birou~left*0.6; d03_coridor@pe
d04 | d04_birou~in*2.8; d05_furca@îi~left
d05 | d05_furca~in*2.2
d06 | d06_faruri
d07 | a07_receptor~in*2.2; d05_furca@care~right*4.0
d08 | d08_dosar; d08_dosar@când~in*2.6; m_an2_decolare+4.4*2.0
e01 | m_an2_porn*3.4; g:ora655@a
e02 | g:sectiune; e02_interior@copiii
e03 | g:paisprezece
e04 | m_an2_decolare*0.3; m_an2_decolare+3.4*3.6
e05 | m_an2_decolare*5.0
f01 | g:radar; m_an2_jos@așa*0.2
f02 | g:bloc
f03 | m_an2_cabluri*0.3
f04 | b05_granita~left*3.4; m_an2_sus@nimeni*0.2
f05 | f05_binoclu; f05_binoclu@notează~in*2.4
f06 | f06_camp; m_an2_jos@avioane*3.2
f07 | f07_geam
f08 | m_an2_jos*1.4; f06_camp@să#2~in*3.0
g01 | g01_miros; e02_interior@copiilor~left*2.6
g02 | f07_geam~in*2.2; m_an2_razant@la*1.6
g03 | g03_ploaie; g03_ploaie@pilotul~in*2.4
g04 | m_an2_sus*2.0
g05 | g05_harta; g:harta_gata@de
g06 | g06_deal; g:radar2@pentru
g07 | g07_elicopter
g08 | e03_brate~in*3.0; e02_interior@tot~in*1.2
g09 | g07_elicopter+2.2~left*3.2
h01 | h02_dealuri; g:traseu3@acum
h02 | g:cercuri; m_an2_sus@deasupra*3.6
h03 | e02_interior~right*4.0; e03_brate+3.0~left*2.0; h02_dealuri@și~left*3.0
h04 | h04_copil; h07_sat@îi~right
h05 | h05_zero
h06 | m_an2_cabluri*1.0; m_an2_cabluri@pe*3.0
h07 | h07_sat~in*2.0; h04_copil@cele~left*3.0
h08 | m_an2_jos*4.2; g03_ploaie@e~right*4.0
h09 | m_an2_porumb*2.4; m_an2_porumb+3.2*5.0
h10 | m_an2_constr*4.6
h11 | h11_fermier; h12_usa@dinăuntru
h12 | h12_usa~in*2.4
h13 | h11_fermier~in*3.0
h14 | h14_coboara
h15 | h15_sticla; h15_han@satul
h16 | h17_libertate; h17_libertate@răspunde~right*2.4
h17 | h17_libertate~in*2.6
h18 | h18_cabina; h18_cabina@unor~in*2.4; c05_becuri@să~right*2.0
h19 | d02_umbra~right*3.0; a07_receptor@sunaseră~left*3.6
i01 | g:piratul; i01_stampila@acțiunea
i02 | i02_mapa; i02_mapa@ambasadorul~in*2.6
i03 | d08_dosar~right*4.0; g:lumea@la
i04 | i04_tribunal; g:trei_luni@trei
i05 | i05_inapoi
i06 | i06_scaune; g:douazeci@în#2
i07 | i07_poze; i07_poze@le#2~in*2.8; g:poze121@121
i08 | i08_plic; i08_plic@scria~in*2.6; d08_dosar@arhiva~left*3.4
i09 | i09_scaun; i09_scaun@soția~in*2.8
j01 | j01_australia; g:australia@în#2
j02 | j02_lan; m_an2_jos@tot#2*5.0
j03 | j03_iarba; j03_iarba+3.0~right*2.4; g:ani33@avea
j04 | j03_iarba~in*2.6; d08_dosar@noi~in*3.0
j05 | d08_dosar~left*4.6; g:australia2@până
j06 | j06_imping; j06_imping@l~in*2.6
j07 | j07_gol
j08 | j08_vama; j08_vama@azi~in*2.8
j09 | j07_gol~in*2.6; m_an2_razant@și*1.3
T | m_an2_razant*0.6
Z | g:end2
"""
T=re.sub(r"(?m)^([a-j]\d\d) \|",r"e5\1 |",T)
S,ORDINE=dsl.citeste(T); ORDINE=[k for k in ORDINE if k not in("T","Z")]
S["T"][0][3]["title"]=("CINCI SCAUNE","douăzeci de oameni")
TITLU_DUPA="e5a08"; P="e5"; CAPITOLE=[P+x for x in("b01","c01","d01","e01","f01","g01","h01","i01","j01")]; GAP=.45; LEAD=1.0
PAUSE={P+k:v for k,v in dict(a03=.7,a04=1.0,a05=1.0,a06=.8,a07=.8,a08=1.0,b03=.7,b07=.8,b09=.6,b10=1.6,c03=.8,c06=1.4,c07=1.6,d02=.7,d05=1.0,d07=.8,d08=1.6,e01=.9,e03=1.0,e05=2.0,f03=.8,f04=1.0,f07=1.0,f08=1.4,g04=1.4,g08=1.2,g09=1.8,h05=.9,h06=1.0,h09=1.6,h10=1.6,h11=.8,h12=1.2,h13=1.8,h15=1.4,h16=.6,h17=1.8,h18=1.1,h19=2.2,i05=.8,i07=.8,i08=1.0,i09=1.8,j02=1.0,j04=1.0,j05=1.2,j07=1.6,j08=1.3,j09=1.8).items()}
DIALOG={"e5h12","e5h17"}
def lab(k,kind,id_): return {} if k in("T","Z") or kind=="g" else {"lab":"DIALOG DUPĂ MĂRTURII" if k in DIALOG else "RECONSTITUIRE"}
def D(k,i,**o): S[P+k][i][3].update(o)
D("a01",0,date="3 IULIE 1980 · LÂNGĂ ARAD"); D("c04",0,date="2 IULIE 1980"); D("h01",0,date="AUSTRIA"); D("j01",0,date="OCTOMBRIE 1980")
D("j03",0,date="6 NOIEMBRIE 1986 · BALLARAT"); D("b01",0,nume="AUREL POPESCU",rol="pilot, 27 de ani")
BG=dict(incercari="",cote="",sfecla="",traseu="",traseu2="",litri="c02_butoaie",ora2="d01_disc",ora655="a06_masini",sectiune="",paisprezece="e02_interior",radar="",radar2="",bloc="",harta_gata="",traseu3="",cercuri="",piratul="d08_dosar",lumea="",trei_luni="i04_tribunal",douazeci="i06_scaune",poze121="i07_poze",australia="",australia2="",ani33="j03_iarba",end2="j03_iarba")
A=lambda k:P+k
MUZICA=[("heist",A("a01"),-.2,"T",4.4,.05,3.,1),("memory_piano",A("c05"),0,A("c07"),2.6,2.,3.,-1),("vault_run",A("d01"),-.2,A("d08"),3.6,1.5,2.5,0),("heist",A("e01"),-.2,A("e05"),3.0,.5,2.5,1),("vault_run",A("f01"),-.2,A("f04"),2.0,1.,2.5,0),("vault_run",A("h04"),-.2,A("h09"),2.6,1.,.6,1),("memory_piano",A("h13"),0,A("h17"),2.4,1.5,3.,0),("memory_piano",A("i07"),-.2,A("i09"),3.,2.,3.,-1),("memory_piano",A("j06"),0,"END",0,2.5,4.5,0)]
LOVITURI=[((A("a07"),.1),.28),(("T",.45),.34),((A("d05"),.1),.26),((A("h09"),2.6),.30),((A("h19"),.9),.34),((A("j03"),2.6),.26)]
AMBIANTE=[("vant","e5a06",0,3.,-32)]
AMB_ID={"m_an2":("motor",-30)}
EFECTE=[("cell_door","a07_receptor",.1,-32),("phone_line","d02_umbra",0,-33),("tick","d05_furca",.2,-31),("steps_leaves","a02_urca",0,-31),("money","c04_furtun",0,-40),("rain_soft","g03_ploaie",0,-26),("paper","d08_dosar",.2,-31),("breach","i01_stampila",.5,-28),("paper","i02_mapa",.1,-32),("court_room","i04_tribunal",0,-34),("cabinet","i07_poze",.1,-32),("paper","i08_plic",.2,-33),("night_crickets","c05_becuri",0,-33),("night_crickets","h18_cabina",0,-33),("summer_field","h02_dealuri",0,-33),("summer_field","h14_coboara",0,-32),("crow","j03_iarba",.8,-36),("car_leave","j08_vama",0,-34),("steel_door","c07_cheie",.2,-33),("wind_forest","j07_gol",0,-34),("raid_shouts","j06_imping",0,-36),("train_brake","m_an2_porumb",0,-60)]
