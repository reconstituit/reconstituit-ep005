"""Planul de cadre al ep. 005 (evadarea cu AN-2). Sintaxa: core/montaj/dsl.py, tl.py."""
import dsl,re
T="""
a01 | m_an2_merge; a06_masini@un~right!fog
a02 | m_an2_asambl; a02_urca@20~in!fog
a03 | a03_mana; e03_brate@cel~in!dust
a04 | m_an2_porn*0.2
a05 | r5_mansa; g:incercari+1.2
a06 | r5_chei; r5_roua@drum
a07 | a07_receptor
a08 | m_an2_peste; m_an2_cabluri+3.4*0.4
b01 | b01_pilot; m_an2_stropit@meseria
b02 | m_an2_fata; m_an2_aripi+3.2; m_an2_jos@dar*0.6
b03 | g:cote; m_an2_motor+3.0; g:sfecla@austriecii
b04 | b04_masa; r5_rama@iar
b05 | b05_granita; r5_ghiseu@sau
b06 | b06_cana; r5_salopeta@dacă
b07 | b07_maini; r5_curte@pleacă
b08 | g:traseu; g:traseu2@peste
b09 | b09_calendar; r5_tacere@timp
b10 | b10_perdea~in
c01 | c01_ac; r5_joja+1.5
c02 | c02_butoaie; g:litri@până
c03 | c03_registru
c04 | r5_harta_camp; c04_furtun@și
c05 | c05_becuri
c06 | c06_genti; r5_sertar@tu
c07 | c07_cheie
d01 | g:ora2; d01_disc@la
d02 | d02_umbra~in
d03 | d04_birou~left*0.6; d03_coridor@pe
d04 | r5_ofiter; d05_furca@îi~left
d05 | r5_lampa
d06 | d06_faruri
d07 | r5_fire; r5_usa_birou@care
d08 | d08_dosar; r5_birou_gol@când; m_an2_razant+4.4*3.0
e01 | r5_ceas655; g:ora655@a
e02 | g:sectiune; e02_interior@copiii
e03 | g:paisprezece
e04 | m_an2_coada; m_an2_roti+3.4
e05 | m_an2_desprinde
f01 | g:radar; m_an2_umbra@așa
f02 | g:bloc
f03 | r5_stalpi
f04 | r5_fasie; m_an2_sus@nimeni*0.2
f05 | f05_binoclu; r5_carnet@notează
f06 | f06_camp; r5_stropit@avioane
f07 | f07_geam
f08 | m_an2_lateral; r5_tractor@să#2
g01 | g01_miros; r5_copil@copiilor
g02 | r5_adulti; r5_pamant@la
g03 | g03_ploaie; r5_parbriz@pilotul
g04 | r5_raze
g05 | g05_harta; g:harta_gata@de
g06 | g06_deal; g:radar2@pentru
g07 | g07_elicopter
g08 | r5_strans; r5_elicopter2@tot
g09 | r5_pleaca+2.2
h01 | h02_dealuri; g:traseu3@acum
h02 | g:cercuri; m_an2_cerc@deasupra
h03 | r5_maria; r5_picnic+3.0; r5_post@și
h04 | h04_copil; h07_sat@îi~right
h05 | h05_zero
h06 | m_an2_sub_fir; r5_pilon@pe
h07 | r5_primar; r5_femei@cele
h08 | r5_fasie_iarba; r5_iarba_uda@e
h09 | m_an2_ating; m_an2_porumb2+3.2
h10 | r5_liniste
h11 | h11_fermier; h12_usa@dinăuntru
h12 | r5_barbat
h13 | r5_palarie
h14 | h14_coboara
h15 | h15_sticla; h15_han@satul
h16 | h17_libertate; r5_reporter@răspunde
h17 | r5_orizont
h18 | h18_cabina; r5_monede@unor; r5_telefon_hol@să
h19 | r5_geam_mat; r5_receptor_jos@sunaseră
i01 | g:piratul; i01_stampila@acțiunea
i02 | i02_mapa; r5_ambasada@ambasadorul
i03 | r5_tipar; g:lumea@la
i04 | i04_tribunal; g:trei_luni@trei
i05 | i05_inapoi
i06 | i06_scaune; g:douazeci@în#2
i07 | i07_poze; r5_perchezitie@le#2; g:poze121@121
i08 | i08_plic; r5_scrie@scria; r5_arhiva@arhiva
i09 | i09_scaun; r5_sotie@soția
j01 | j01_australia; g:australia@în#2
j02 | j02_lan; r5_australia@tot#2
j03 | j03_iarba; r5_fum+3.0; g:ani33@avea
j04 | r5_casca; r5_lupa@noi
j05 | r5_umbra_aus; g:australia2@până
j06 | j06_imping; r5_umeri@l
j07 | j07_gol
j08 | j08_vama; r5_buletin@drumul
j09 | r5_scaune; m_an2_final@și
T | m_an2_titlu
Z | g:end2
"""
T=re.sub(r"(?m)^([a-j]\d\d) \|",r"e5\1 |",T)
S,ORDINE=dsl.citeste(T); ORDINE=[k for k in ORDINE if k not in("T","Z")]
S["T"][0][3]["title"]=("CINCI SCAUNE","douăzeci de oameni")
TITLU_DUPA="e5a08"; P="e5"; CAPITOLE=[P+x for x in("b01","c01","d01","e01","f01","g01","h01","i01","j01")]; GAP=.45; LEAD=1.0
PAUSE={P+k:v for k,v in dict(a02=.95,c02=1.05,a03=.7,a04=1.0,a05=1.0,a06=.8,a07=.8,a08=1.0,b03=.7,b07=.8,b09=.6,b10=1.6,c03=.8,c06=1.4,c07=1.6,d02=.7,d05=1.0,d07=.8,d08=1.6,e01=.9,e03=1.0,e05=2.0,f03=.8,f04=1.0,f07=1.0,f08=1.4,g04=1.4,g08=1.2,g09=1.8,h05=.9,h06=1.0,h09=1.6,h10=1.6,h11=.8,h12=1.2,h13=1.8,h15=1.4,h16=.6,h17=1.8,h18=1.1,h19=2.2,i05=.8,i07=.8,i08=1.0,i09=1.8,j02=1.0,j04=1.0,j05=1.2,j07=1.6,j08=1.3,j09=1.8).items()}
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
AMB_MAX={"m_an2_porn":2.2}
AMB_ID={"m_an2":("motor",-30)}
EFECTE=[("cell_door","a07_receptor",.1,-32),("phone_line","d02_umbra",0,-33),("tick","d05_furca",.2,-31),("steps_leaves","a02_urca",0,-31),("money","c04_furtun",0,-40),("rain_soft","g03_ploaie",0,-26),("paper","d08_dosar",.2,-31),("breach","i01_stampila",.5,-28),("paper","i02_mapa",.1,-32),("court_room","i04_tribunal",0,-34),("cabinet","i07_poze",.1,-32),("paper","i08_plic",.2,-33),("night_crickets","c05_becuri",0,-33),("night_crickets","h18_cabina",0,-33),("summer_field","h02_dealuri",0,-33),("summer_field","h14_coboara",0,-32),("crow","j03_iarba",.8,-36),("car_leave","j08_vama",0,-34),("steel_door","c07_cheie",.2,-33),("wind_forest","j07_gol",0,-34),("raid_shouts","j06_imping",0,-36),("train_brake","m_an2_porumb",0,-60)]
