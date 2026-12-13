"""Prototype only. No real access control; no network or publication."""
import json, hashlib, pathlib, copy, unittest
from jsonschema import Draft202012Validator, FormatChecker
P=pathlib.Path(__file__).parent
load=lambda p:json.loads(p.read_text())
SC={p.name.split('.')[0]:load(p) for p in (P/'schemas').glob('*.json')}
F=load(P/'examples/fixture.json')
key=lambda r:(r['id'],r['version'])
def validate(f):
    records={}; policies={}
    for typ,schema in SC.items():
        Draft202012Validator.check_schema(schema)
        for r in f[typ]:
            Draft202012Validator(schema,format_checker=FormatChecker()).validate(r)
            if typ=='security':
                if r['id'] in policies: raise ValueError('ambiguous policy')
                policies[r['id']]=r
            elif typ not in ('rector','view'):
                if key(r) in records: raise ValueError('duplicate identity/version')
                records[key(r)]=(typ,r)
    for typ,r in records.values():
        if r['policy'] not in policies: raise ValueError('missing policy')
        refs=r['members']+r['federations'] if typ=='index' else [r[k] for k in ('subject','object','evidence')] if typ=='relation' else []
        for ref in refs:
            if key(ref) not in records: raise ValueError('dangling reference')
        if typ=='index' and any(records[key(x)][0]!='index' for x in r['federations']): raise ValueError('not a federation')
        if typ=='relation' and (records[key(r['evidence'])][0]!='document' or (r['validTo'] and r['validTo']<r['validFrom'])): raise ValueError('invalid evidence or temporal interval')
    return records,policies

def compose(f,root=('root','1'),principal='reader',operation='publish',purpose='demo',as_of='2026-12-13'):
    records,policies=validate(f); seen=set(); selected=set()
    def allowed(k, trail=frozenset()):
        if k in trail: return False
        typ,r=records[k]; policy=policies[r['policy']]
        if policy['classification']=='non_transferable': return False
        if operation=='publish' and (policy['classification']!='public_authorized' or (typ=='document' and (r['diffusion']!='authorized' or r['custody']!='public_authorized'))): return False
        if not any(g['principal']==principal and g['operation']==operation and g['purpose']==purpose and g['validFrom']<=as_of<=g['validTo'] for g in policy['grants']): return False
        return typ!='relation' or all(allowed(key(r[x]),trail|{k}) for x in ('subject','object','evidence'))
    def visit(k):
        if k in seen or not allowed(k): return
        seen.add(k); typ,r=records[k]; selected.add(k)
        if typ=='index':
            for child in r['members']+r['federations']: visit(key(child))
        elif typ=='relation':
            for child in ('subject','object','evidence'): visit(key(r[child]))
    if root not in records or records[root][0]!='index': raise ValueError('invalid root')
    visit(root)
    inputs=[{'id':i,'version':v} for i,v in sorted(selected)]
    payload=[records[k][1] for k in sorted(selected)]
    # Internal digest only: never export raw index members or policy records.
    digest=hashlib.sha256(json.dumps({'inputs':inputs,'records':payload,'asOf':as_of,'principal':principal,'operation':operation,'purpose':purpose,'ruleVersion':'explicit-v0.1'},sort_keys=True).encode()).hexdigest()
    result={'id':'demo-view','version':'1','index':{'id':root[0],'version':root[1]},'principal':principal,'operation':operation,'purpose':purpose,'asOf':as_of,'ruleVersion':'explicit-v0.1','inputs':inputs,'digest':digest}
    Draft202012Validator(SC['view'],format_checker=FormatChecker()).validate(result)
    return result
class Tests(unittest.TestCase):
    def test_schemas(self): validate(F)
    def test_cycle_dedup(self): self.assertEqual(len(compose(F)['inputs']),6)
    def test_private(self): self.assertNotIn('hidden',[x['id'] for x in compose(F)['inputs']])
    def test_default_deny(self): self.assertEqual(compose(F,principal='unknown')['inputs'],[])
    def test_ai_separate(self): self.assertEqual(compose(F,operation='ai_process')['inputs'],[])
    def test_expiry(self): self.assertEqual(compose(F,as_of='2027-01-01')['inputs'],[])
    def test_revoke(self):
        f=copy.deepcopy(F); f['security'][0]['grants']=[]; self.assertEqual(compose(f)['inputs'],[])
    def test_reproducible(self): self.assertEqual(compose(F),compose(copy.deepcopy(F)))
    def test_move(self):
        f=copy.deepcopy(F); f['document'][0]['canonicalReference']='synthetic/new.md'; self.assertEqual(compose(F)['inputs'],compose(f)['inputs'])
    def test_duplicate(self):
        f=copy.deepcopy(F); f['identity'].append(f['identity'][0]); self.assertRaises(ValueError,validate,f)
    def test_dangling(self):
        f=copy.deepcopy(F); f['identity'].pop(); self.assertRaises(ValueError,validate,f)
    def test_relation_privacy(self):
        f=copy.deepcopy(F); f['identity'][1]['policy']='private'; self.assertNotIn('rel',[x['id'] for x in compose(f)['inputs']])
    def test_temporal(self):
        f=copy.deepcopy(F); f['relation'][0]['validTo']='1900-01-01'; self.assertRaises(ValueError,validate,f)
    def test_source_hash(self): self.assertEqual(F['document'][0]['sha256'],hashlib.sha256((P/'examples/source.md').read_bytes()).hexdigest())
    def test_no_publication(self):
        f=copy.deepcopy(F); f['document'][0]['diffusion']='not_authorized'; self.assertNotIn('doc',[x['id'] for x in compose(f)['inputs']])
if __name__=='__main__': unittest.main(verbosity=2)
