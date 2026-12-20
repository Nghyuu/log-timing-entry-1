import os,re
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
n=os.listdir(i)[0]
print(sum(map(int,re.findall('took=(\d+)ms',open(i+'/'+n).read()))),file=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w'))