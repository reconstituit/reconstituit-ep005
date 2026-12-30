"""Fermierul care strigă (varianta aleasă de proprietar, 31 dec 2026, 00:37): text mai mare, care stârnește curiozitate."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
B=lambda:low(base("src/t5_porumb_a_e.jpg",0,.9,.95,.68,1.2),330,.6)
go("ep005_8_cati.jpg",B(),[("CÂȚI?!",1262,632,335,RD,"r")])
go("ep005_9_deunde.jpg",B(),[("DE UNDE?!",1262,645,262,RD,"r")])
go("ep005_10_cine.jpg",B(),[("CINE-S",1258,440,205,I,"r"),("ĂȘTIA?!",1262,655,240,RD,"r")])
