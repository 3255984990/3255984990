"""Inspect MIT-BIH .atr annotation files (independent cross-check parser)."""
import sys, os, collections

CODE2SYM = {1:'N',2:'L',3:'R',4:'a',5:'V',6:'F',7:'J',8:'A',9:'S',10:'E',11:'j',12:'/',13:'Q',
            14:'~',16:'|',18:'s',19:'T',20:'*',21:'D',22:'"',23:'=',24:'p',25:'B',26:'^',27:'t',
            28:'+',29:'u',30:'?',31:'!',32:'[',33:']',34:'e',35:'n',36:'@',37:'x',38:'f',39:'(',40:')',41:'r'}
QRS_CODES = set(range(1,14)) | {25,30,31,34,35,38,41}

def read_atr(path):
    b = open(path,'rb').read()
    pos = 0
    t = 0
    num = 0
    sub = 0
    chn = 0
    anns = []
    while pos + 2 <= len(b):
        w = b[pos] | (b[pos+1] << 8)
        pos += 2
        dt = w & 0x3FF
        typ = (w >> 10) & 0x3F
        if typ == 0 and dt == 0:
            break
        if typ == 59:  # SKIP, PDP-11 long: high word first
            hi = b[pos] | (b[pos+1] << 8)
            lo = b[pos+2] | (b[pos+3] << 8)
            pos += 4
            t += (hi << 16) | lo
        elif typ == 60:  # NUM: num is stored in the 10-bit field, no extra bytes
            num = dt
        elif typ == 61:  # SUB: subtype is stored in the 10-bit field
            sub = dt
        elif typ == 62:  # CHN: chan is stored in the 10-bit field
            chn = dt
        elif typ == 63:  # AUX
            aux = b[pos:pos+dt].decode('latin-1')
            pos += dt
            if dt % 2:
                pos += 1
            if anns:
                anns[-1][3] = aux
            else:
                anns.append((t, -1, '', aux))  # orphan aux
        else:
            t += dt
            anns.append([t, typ, CODE2SYM.get(typ, '?'), ''])
    return anns

if __name__ == '__main__':
    d = os.path.join(os.path.dirname(__file__), '..', 'data', 'mitdb')
    for rec in ['100','101','102','103','104','105','106','107','108','109','111','112','113','114','115','116','117']:
        anns = read_atr(os.path.join(d, rec + '.atr'))
        cnt = collections.Counter(a[2] for a in anns)
        nq = sum(1 for a in anns if a[1] in QRS_CODES)
        print(rec, 'total', len(anns), 'qrs', nq, 'dist', dict(cnt))
        if rec == '100':
            print('  first 12:', anns[:12])
