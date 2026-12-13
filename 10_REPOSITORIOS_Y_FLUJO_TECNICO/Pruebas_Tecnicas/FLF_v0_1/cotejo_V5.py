"""Limited coexistence tests; no migration or runtime compatibility claim."""
import hashlib, json, pathlib, sys, unittest, copy
from jsonschema import Draft202012Validator as V, FormatChecker
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
# Exact baseline, not silently substitute newer schemas.
refs={'common-knowledge-item.schema.json':'fc63f05cdd5554188d33e5c3bd39dc4236adf6f5','knowledge-invocation.schema.json':'783eb0599ddcd137f19b813c4effbfe3861df31f'}
def load(n):
 b=(root/'apps/framework-v5/src/schemas'/n).read_bytes(); assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==refs[n], 'baseline changed; re-audit'; s=json.loads(b); V.check_schema(s);return V(s,format_checker=FormatChecker())
c=load('common-knowledge-item.schema.json'); i=load('knowledge-invocation.schema.json')
item={'id':'synthetic:v5:one','type':'artifact','title':'Synthetic source','owner':'COMMON','profiles':['IT'],'maturityStatus':'proposed','verificationStatus':'pending_primary_source','provenance':{'sourceTitle':'Synthetic source','migrationDate':'2026-12-13','migrationMethod':'synthetic test'},'domains':[],'keywords':[],'annotations':[],'relations':[],'migrationIssues':[]}
inv={'id':'synthetic:inv','profiles':['IT'],'knowledgeIds':[item['id']],'need':'Test','purpose':'Test','interpretation':'Synthetic','consequence':'None','createdAt':'2026-12-13T00:00:00Z'}
class Tests(unittest.TestCase):
 def test_v5_item(self): c.validate(item)
 def test_v5_invocation(self): i.validate(inv); self.assertEqual(inv['knowledgeIds'],[item['id']])
 def test_closed_item(self): self.assertFalse(c.is_valid(dict(item,flfPolicy='test')))
 def test_person_not_v5(self): self.assertFalse(c.is_valid(dict(item,type='person')))
 def test_closed_invocation(self): self.assertFalse(i.is_valid(dict(inv,flfView='test')))
 def test_separate_flF_record(self):
  s=json.loads((root/'07_PLANTILLAS_Y_MODELOS/Modelos_Datos/FLF_v0_1/schemas/identity.schema.json').read_text()); v=V(s,format_checker=FormatChecker()); f=json.loads((root/'10_REPOSITORIOS_Y_FLUJO_TECNICO/Pruebas_Tecnicas/FLF_v0_1/examples/fixture.json').read_text()); v.validate(f['identity'][0]); self.assertFalse(c.is_valid(f['identity'][0])); self.assertFalse(v.is_valid(item))
 def test_view_not_invocation(self):
  f=json.loads((root/'10_REPOSITORIOS_Y_FLUJO_TECNICO/Pruebas_Tecnicas/FLF_v0_1/examples/view.generated.json').read_text()); self.assertFalse(i.is_valid(f))
if __name__=='__main__': unittest.main(argv=[sys.argv[0]],verbosity=2)
