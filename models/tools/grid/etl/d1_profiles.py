"""Downloads the ReEDS weather and demand profiles from Zenodo and checks each file against the MD5 in ReEDS's remote_files.csv. Raw files stay outside the repository (GRID_RAW/zen)."""
import subprocess,csv,hashlib,os,sys,concurrent.futures as cf,json,urllib.request
D=os.environ.get('GRID_RAW','raw')+'/zen/'
md={r['filename']:(r['record_id'],r['md5']) for r in csv.DictReader(open(os.environ.get('GRID_REEDS','/home/user/reeds-model/reeds/inputs')+'/remote_files.csv'))}
CH=64*2**20
def part(u,fn,i,size):
    a=i*CH;b=min(size,a+CH)-1
    for k in range(8):
        r=subprocess.run(['curl','-sf','--max-time','300','--speed-limit','20000','--speed-time','30','-r',f'{a}-{b}','-o',f'{fn}.p{i}',u])
        if r.returncode==0 and os.path.getsize(f'{fn}.p{i}')==b-a+1: break
    else: raise SystemExit('fail '+fn)
    fd=os.open(fn,os.O_WRONLY);os.pwrite(fd,open(f'{fn}.p{i}','rb').read(),a);os.close(fd);os.remove(f'{fn}.p{i}')
for f in ['demand_historic.h5','demand_EER2025_IRAlow.h5','demand_EER2025_Baseline_AEO2023.h5','temperature_state.h5','cf_distpv_county.h5','cf_wind-ofs_limited.h5','cf_upv_reference.h5','cf_wind-ons_reference.h5']:
    rec,m=md[f];u=f'https://zenodo.org/api/records/{rec}/files/{f}/content'
    size=[x['size'] for x in json.load(urllib.request.urlopen(f'https://zenodo.org/api/records/{rec}'))['files'] if x['key']==f][0]
    fn=D+f; open(fn,'wb').truncate(size)
    with cf.ThreadPoolExecutor(6) as ex: list(ex.map(lambda i:part(u,fn,i,size),range((size+CH-1)//CH)))
    h=hashlib.md5()
    with open(fn,'rb') as fh:
        while b:=fh.read(2**24): h.update(b)
    print(f,size,'OK' if h.hexdigest()==m else 'MD5 BAD',flush=True)
for r,f in [(18827074,'sc_wind-ons_reference.csv'),(18827074,'sitemap.csv'),(18826700,'sc_upv_reference.csv'),(22771083,'sc_wind-ofs_limited.csv'),(22771083,'sitemap_offshore.csv')]:
    subprocess.run(['curl','-sf','-o',D+f,f'https://zenodo.org/api/records/{r}/files/{f}/content'])
print('done')
