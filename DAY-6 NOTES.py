                                                    INDEXING (NUMBERING)
#SYNTAX:
        A[]
                                                    
1. POSITIVE INDEXING:

    A=" H A N I"
        0 1 2 3

2. NEGATIVE INDEXING:

    A= "  H  A  N  I  "
         -4 -3 -2 -1

#one space is considered as one character.

#POSITIVE INDEXING
a="VIJAYAWADA"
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

                                            SLICING (CUT)

#SYNTAX:
        A[X:Y], X ==> STARTING VALUE; Y ==> ENDING VALUE

1. POSITIVE SLICING
2. NEGATIVE SLICING

#POSITIVE SLICING
a="CODEGNAN"
a[0]+a[1]+a[2]+a[3]
'CODE'
a[0:3] #GIVE +1 FOR ENDING VALUE
'COD'
a[0:4]
'CODE'
a[4:8]
'GNAN'
a[:4]   #prints until 4
'CODE'
a[4:]   #prints after 4
'GNAN'

#NEGATIVE SLICING
a="TIME IS VERY PRECIOUS"
a[-8:]
'PRECIOUS'
b="EVERY DAY IS A LEARNING"
b[-8:]
'LEARNING'
b[-17:-14]
'DAY'
b[-23:-18]
'EVERY'

                                        STRIDING
                                        
#SYNTAX:
        A[X:Y:Z], X ==> STARTING VALUE; Y ==>ENDING VALUE; Z ==> INCREMENT
#[A:B:C]  ==>A=STARTING,  B=ENDING,  C=INCREMENT
a="DATA SCIENCE"
a[::]
'DATA SCIENCE'
a[::1]
'DATA SCIENCE'
a[::2]
'DT CEC'

