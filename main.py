from os import*
from re import*
i=getenv('MAKEFUN_INPUT_DIR','/input');o=getenv('MAKEFUN_OUTPUT_DIR','/output');f=listdir(i)[0]
makedirs(o,exist_ok=1);del open
open(o+'/'+f[:-2]+'out','w').write(str(sum(map(int,findall(r'took=(\d{1,30})ms',open(i+'/'+f).read())))))