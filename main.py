def yearstart(y):
    fst=[]
    b=0
    if y%4!=0:
        while y<2030:
            fst.append(y)
            y+=11
            b+=1
            if b%3==0:
                y-=5
    else:
        while y<2030:
            fst.append(y)
            y+=28
    return fst
    
mnweek=yearstart(19)
tuweek=yearstart(3)
wdweek=yearstart(15)
thweek=yearstart(27)
frweek=yearstart(11)
srweek=yearstart(23)
suweek=yearstart(7)

MNWEEK=yearstart(8)
TUWEEK=yearstart(20)
WDWEEK=yearstart(4)
THWEEK=yearstart(16)
FRWEEK=yearstart(28)
SRWEEK=yearstart(12)
SUWEEK=yearstart(24)

a=int(input('''

                   YEAR     '''))
                   
def simpleweek(qw):
    wq=[]        
    for x in qw[1:]:
        wq.append(x)
    wq.append(qw[0])
    return wq                                    

W=['MON','TUES','WEDNES','THURS','FRY','SATUR','SUN']
W1=[]
for x in W:
    W1.append(x+'DAY')

W2=simpleweek(W1)
W3=simpleweek(W2)
W4=simpleweek(W3)
W5=simpleweek(W4)
W6=simpleweek(W5)
W7=simpleweek(W6)

if a%4!=0:
    b=366
    f=59
else:
    b=367
    f=60

year=[]
week=[]
if a in mnweek or a in MNWEEK:
    week=W1
elif a in tuweek or a in TUWEEK:
    week=W2
elif a in wdweek or a in WDWEEK:
    week=W3
elif a in thweek or a in THWEEK:
    week=W4
elif a in frweek or a in FRWEEK:
    week=W5
elif a in srweek or a in SRWEEK:
    week=W6
elif a in suweek or a in SUWEEK:
    week=W7
else:
    print('Fuck!')
    
for x in range(1,b):
    for y in week:
        year.append(y)

january=year[0:31]
february=year[31:f]
march=year[f:f+31]
f=f+31
april=year[f:f+30]
f=f+30
may=year[f:f+31]
f=f+31
june=year[f:f+30]
f=f+30
jule=year[f:f+31]
f=f+31
august=year[f:f+31]
f=f+31
september=year[f:f+30]
f=f+30
october=year[f:f+31]
f=f+31
november=year[f:f+30]
f=f+30
december=year[f:f+31]

YEAR=[january,february,march,april,may,june,jule,august,september,october,november,december]

MONTH=YEAR[int(input('''   
                   Month    '''))-1]
DAY=MONTH[int(input('''   
                   Day      '''))-1]
print('\n',' '*17,DAY,'! ! !')
