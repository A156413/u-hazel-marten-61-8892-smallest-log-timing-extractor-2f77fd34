import os,re
i=os.getenv('MAKEFUN_INPUT_DIR','/input');f=i+'/'+os.listdir(i)[0]
open(f.replace(i,os.getenv('MAKEFUN_OUTPUT_DIR','/output'),1)[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(f).read())))))
