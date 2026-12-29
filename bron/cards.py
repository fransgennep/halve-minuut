import random,json,collections
R={'a':{"Willem Alexander's broer Constantijn":"Prins Constantijn","Rico Kwadraat":"Enzo Knol","Ali B":"Typhoon","Marco Borsato":"Thomas Acda","Mona Keijzer":"Angela Merkel","Matthijs van Nieuwkerk":"Eva Jinek","Bram Moszkowicz":"Jack van Gelder","Peter R. de Vries":"Wendy van Dijk","Claude":"Douwe Bob"},
'b':{"Kaag":"Loosdrechtse Plassen","Marktplaats":"Vondelpark","Amsterdam Arena":"Johan Cruijff Arena","Disneyland Parijs":"Disneyland"},
'c':{"Hotel Rwanda":"Even tot hier","The Voice of Holland":"X Factor","Zondag met Lubach":"De Avondshow","Hamilton":"Les Misérables"},
'd':{"Marktplaats-koopje":"Marktplaats","Garlic press":"Knoflookpers","Stanley Cup":"Stanley-beker","Hugo":"Espresso Martini","Hema-worst":"HEMA-worst","Barbiepop":"Kleurplaat","Philips":"Douwe Egberts","Stofzuiger":"Dweil","Champagne":"Prosecco"},
'e':{"Freekick":"Vrije trap","Brandweerman":"Dierenarts","Bridge":"Domino","Sinterklaasavond":"Pakjesavond"}}
# Af en toe iets uit Nijmegen, Wijchen en Gennep: hoogstens één per kaartje.
LOCAL={'a':{"Karin Bloemen":"Gers Pardoel","Jack van Gelder":"Ben Saunders","Anky van Grunsven":"Claude","Karl Lagerfeld":"Tim Swinkels","Rico Verhoeven":"Dionne Stax","Rutger Bregman":"Ronnie Ruysdael","Ellen ten Damme":"Sieneke","Thomas Acda":"Karel de Grote","Wibi Soerjadi":"Frank Boeijen"},
'c':{"Vier Jaargetijden":"LUX","Guitar Hero":"muZIEum","De zeven zussen":"Valkhof Museum","Dallas":"Orientalis","Little Britain":"Fahhh","GTA":"GTA 6","Blackadder":"Sjors & Sjimmie"},
'b':{"Hongkong":"Hong Kong","Tilburg":"Eufraat","Groenland":"Waalkade","Rhodos":"Ooijpolder","Cyprus":"De Bastei","Costa Brava":"Lange Hezelstraat","Finland":"De Vasim","Oostende":"De Lentloper","Algarve":"Duivelsberg","Bordeaux":"Stadseiland Veur-Lent","Mumbai":"Bottendaal","Texas":"Sint-Jansberg","Nice":"Plein 1944","Oslo":"Gaza","Salzburg":"Overasselt","Ardèche":"Radboud Universiteit","Comomeer":"Kronenburgerpark","Noordkaap":"Brakkenstein","Zanzibar":"Lentse Warande","Anfield":"Koningsplein","Wales":"Hertogplein","Corsica":"Faberplein","Knokke":"Grote Markt","Madagaskar":"Hotel de Kroon","Bonaire":"Maasbrug","Zürich":"Stevenstoren","Kaapverdië":"Waalbrug","Durbuy":"Goffertpark","Cinque Terre":"Keizer Karelplein","Gerlos":"Berendonck","Faeröer":"Kasteel Wijchen","Cappadocië":"Genneperhuis","Petra":"Mookerplas","Serengeti":"De Niers"},
'd':{"Waterkoker":"Aarnoutse","Dunschiller":"Replay Toys","Gelnagels":"Het Kaashuis Gennep","Hanenkam":"Novita","Slaapmasker":"Carillon","Kurkentrekker":"De Stadsherberg","Hogedrukspuit":"De Dragonder","Hoorapparaat":"Haartransplantatie","La Place":"Ozempic","Sproeten":"Microplastics","Strijkplank":"Anthropic","Theedoek":"Koeltekaart","Hacky sack":"Page-toiletpapier"},
'e':{"Backpacken":"Ossebraadfeesten","Accountant":"Niersjaarsduik","Lasergame":"Metworstrennen","Vrije trap":"Loc '94","Bobsleeën":"Odido-hack","Blindedarm":"Hantavirus","Bermtoerisme":"Netcongestie","Domino":"Brandstofprijzen","Kruiswoordpuzzel":"Chemsex","Lentekriebels":"Manosphere","Six seven":"67 (six-seven)","Winterdip":"Volleybalfeesten","Side hustle":"Flamingo's","Quiet quitting":"Mè.rtzitting","No-show":"Bombakkes","Tijgermug":"Trekvogels","Catfish":"Vitesse","Karten":"NEC","Backgammon":"Nijmeegse Vierdaagse","Aziatische hoornaar":"Via Gladiola","Fileleed":"Zevenheuvelenloop"}}
r=random.Random(2027);L={}
for k in 'abcde':
    w=[x.strip() for l in open(k+'.txt') for x in l.strip().split('|')]
    for o,n in R[k].items(): assert o in w,o; w[w.index(o)]=n
    for o,n in LOCAL.get(k,{}).items(): assert o in w,o; w[w.index(o)]=n
    r.shuffle(w); L[k]=w
al=[x.lower() for w in L.values() for x in w]; assert len(set(al))==1000,[x for x,n in collections.Counter(al).items() if n>1]
# Stonden al in de lijst, maar tellen ook als eigen woord.
local={n for x in LOCAL.values() for n in x.values()}|{'Vuurwerkverbod','B&B Vol Liefde','Deepfake','Winterberg','Van der Valk','Doornroosje'}
def clash(c):
    if len(local&set(c))>1: return True
    s=[set(t[:6] for t in x.lower().replace('-',' ').split() if len(t)>3) for x in c]
    return any(s[i]&s[j] for i in range(5) for j in range(i)) or any(a!=b and a.lower() in b.lower() for a in c for b in c)
get=lambda i:[L[k][i] for k in 'abcde']
for _ in range(5000):
    bad=[i for i in range(200) if clash(get(i))]
    if not bad: break
    for i in bad: j,k=r.randrange(200),r.choice('abcde'); L[k][i],L[k][j]=L[k][j],L[k][i]
assert not bad
cards=[]
for i in range(200): c=get(i); r.shuffle(c); cards.append(c)

def pile(color,player,game):
    """Dezelfde verdeling als in template.html."""
    a=(game*7919+(1 if color=='blue' else 2))&0xffffffff; ids=[i for i in range(200) if (i%2==0)==(color=='blue')]
    imul=lambda x,y:(x*y)&0xffffffff
    def rnd():
        nonlocal a; a=(a+0x6d2b79f5)&0xffffffff; t=a; t=imul(t^(t>>15),t|1); t^=(t+imul(t^(t>>7),t|61))&0xffffffff; return ((t^(t>>14))&0xffffffff)/4294967296
    for i in range(len(ids)-1,0,-1): j=int(rnd()*(i+1)); ids[i],ids[j]=ids[j],ids[i]
    return [x for i,x in enumerate(ids) if (i%8 if color=='blue' else 7-i%8)==player-1]

# In spel 3 komen deze woorden bij speler 1 tot en met 6 in de eerste kaartjes.
GAME=3
EARLY=['67 (six-seven)','Claude','B&B Vol Liefde','GTA 6','Ben Saunders','Ozempic','Vuurwerkverbod','Winterberg','Fahhh','Odido-hack','Koeltekaart','Netcongestie','Chemsex','Deepfake','Brandstofprijzen','Microplastics','Anthropic','Overasselt','Manosphere','Hantavirus','Gaza']
slots=[(c,p,n) for n in (0,1) for c in ('blue','yellow') for p in range(1,7) if (c,p,n)!=('yellow',2,0)]
plan={('yellow',2,0):'Tim Swinkels',**dict(zip(slots,EARLY))}
target={pile(c,p,GAME)[n]:w for (c,p,n),w in plan.items()}
where=lambda w:next(i for i,c in enumerate(cards) if w in c)
for i,w in target.items(): j=where(w); cards[i],cards[j]=cards[j],cards[i]
assert all(w in cards[i] for i,w in target.items()) and len(target)==22

if __name__=='__main__':
    for i,c in enumerate(cards):
        if local&set(c): print(i,c)
    print(sum(1 for c in cards if local&set(c)),'kaartjes met een eigen woord, hoogstens',max(len(local&set(c)) for c in cards),'per kaartje')
