Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#INDEXING
a="VIJAYAWADA"
a[0]
'V'
a[10]
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    a[10]
IndexError: string index out of range
a[5]
'A'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'VIJAYA'
a="I AM IN CLASS"
a[1]
' '
a[7]
' '
a[1]+a[7]
'  '
a[8]+a[9]+a[10]+a[11]+a[12]
'CLASS'
a="I LOVE PYTHON"
a[2]+a[3]+a[4]+a[5]
'LOVE'
a[7]+a[8]+a[9]+a[10]+a[11]+a[12]
'PYTHON'
b="I AM LEARNING PYTHON COURSE"
a[2]+a[3]
'LO'
b[2]+b[3]
'AM'
b[5]+b[6]+b[7]+b[8]+b[9]
'LEARN'
b[21]+b[22]+b[23]+b[24]+b[25]+b[26]
'COURSE'
c='VIJAYAWADA IS A ROYAL CITY"
SyntaxError: unterminated string literal (detected at line 1)
c="VIJAYAWADA IS A ROYAL CITY"
c[16]+c[17]+c[18]+c[19]+c[20]
'ROYAL'
c[22]+c[23]+c[24]+c[25]
'CITY'
c[11]+c[12]
'IS'

#NEGATIVE INDEXING
a="WORK UNTIL YOU SUCCEED"
a[-17]+a[-16]+a[-15]+a[-14]+a[-13]
'UNTIL'
a[-22]+a[-21]+a[-20]+a[-19]
'WORK'
a[-11]+a[-10]+a[-9]
'YOU'
a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'SUCCEED'
b="SIMPLE IS BETTER THAN COMPLEX"
b[-19]+b[-18]+b[-17]+b[-16]+b[-15]+b[-14]
'BETTER'
b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-21]
'COMPLS'
b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'COMPLEX'
b[-29]+b[-28]+b[-27]+b[-26]+b[-25]+b[-24]
'SIMPLE'


#SLICING
#POSITIVE SLICING
a="CODEGNAN"
a[0]+a[1]+a[2]+a[3]
'CODE'
a[0:3]
'COD'
a[0:4]
'CODE'
a[4:8]
'GNAN'
a[:4]
'CODE'
a[4:]
'GNAN'


a="BEAUTIFUL IS BETTER THAN UGLY"
a[13:19]
'BETTER'
a[0:9]
'BEAUTIFUL'
a[25:28]
'UGL'
a[25:29]
'UGLY'
b="VIZAG IS A CITY OF DESTINY"
B[19:26]
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    B[19:26]
NameError: name 'B' is not defined. Did you mean: 'b'?
b=[19:26]
SyntaxError: invalid syntax
b[19:26]
'DESTINY'
b[11:15]
'CITY'
>>> b[:4]
'VIZA'
>>> b[:5]
'VIZAG'
>>> 
>>> 
>>> #NEGATIVE SLICING
>>> a="TIME IS VERY PRECIOUS"
>>> a[-1:-9]
''
>>> a[-9:-1]
' PRECIOU'
>>> a[-8:0]
''
>>> a[-8:-1]
'PRECIOU'
>>> a[-9:-1]
' PRECIOU'
>>> a[-8:-1:0]
Traceback (most recent call last):
  File "<pyshell#72>", line 1, in <module>
    a[-8:-1:0]
ValueError: slice step cannot be zero
>>> a[-13:-10]
'VER'
>>> a[-13:-9]
'VERY'
>>> a[-21:-17]
'TIME'
>>> a[-8]
'P'
>>> a[-8:]
'PRECIOUS'
>>> b="EVERY DAY IS A LEARNING"
>>> b[-8:]
'LEARNING'
>>> b[-17:-14]
'DAY'
>>> b[-23:-18]
'EVERY'
>>> 
>>> 
>>> #STRIDING
>>> #[A:B:C]  ==>A=STARTING,  B=ENDING,  C=INCREMENT
>>> a="DATA SCIENCE"
>>> a[::]
'DATA SCIENCE'
a[::1]
'DATA SCIENCE'
a[::2]
'DT CEC'
