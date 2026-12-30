"""„CÂȚI?!” (ales de proprietar, 31 dec 2026, 00:42): mâna care arată avionul rămâne vizibilă, textul stă sub ea."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
B=lambda:low(base("src/t5_porumb_a_e.jpg",0,1,.95,.68,1.2),400,.55)
go("ep005_8_cati.jpg",B(),[("CÂȚI?!",1262,640,280,RD,"r")])
