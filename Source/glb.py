import numpy as np,struct,json
from pathlib import Path
buf=bytearray()
d=dict(asset={'version':'2.0','generator':'Dremel 220 Concept 02 mesh export'},scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],materials=[],bufferViews=[],accessors=[])
def arr(a):
 a=a.astype('<f4')
 i=len(d['bufferViews'])
 d['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=a.nbytes,target=34962))
 d['accessors'].append(dict(bufferView=i,componentType=5126,count=len(a),type='VEC3',min=a.min(0).tolist(),max=a.max(0).tolist()))
 buf.extend(a.tobytes())
 return i
for n,c,k,vs,fs in json.load(open(Path(__file__).resolve().parents[1]/'mesh.json')):
 if k.endswith('stage'):continue
 a=np.array(vs).reshape(-1,3)[:,[0,2,1]]*[.001,.001,-.001];t=a[np.array(fs).reshape(-1,3)]
 r=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);l=np.linalg.norm(r,axis=1);ok=l>1e-15;t=t[ok];r=r[ok]/l[ok,None]
 i=len(d['nodes']);d['nodes'].append(dict(name=n,mesh=i));d['scenes'][0]['nodes'].append(i)
 d['materials'].append(dict(name=c,pbrMetallicRoughness=dict(baseColorFactor=[(v/255)**2.2 for v in bytes.fromhex(c)]+[1],metallicFactor=.12,roughnessFactor=.58),doubleSided=True))
 d['meshes'].append(dict(name=n,primitives=[dict(attributes=dict(POSITION=arr(t.reshape(-1,3)),NORMAL=arr(np.repeat(r,3,0))),material=i)]))
d['buffers']=[dict(byteLength=len(buf))];j=json.dumps(d).encode();j+=b' '*(-len(j)%4)
(Path(__file__).resolve().parents[1]/'CAD'/'Dremel-Hybrid.glb').write_bytes(struct.pack('<4s4I',b'glTF',2,28+len(j)+len(buf),len(j),0x4e4f534a)+j+struct.pack('<2I',len(buf),0x004e4942)+buf)
print(len(d['nodes']))
