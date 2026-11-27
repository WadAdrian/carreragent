import io, base64, unittest
from unittest.mock import patch, Mock
from pypdf import PdfReader
from engine import *

P={'name':'Jordan Example','contact':'jordan@example.com | Boston, MA','targets':'Software Engineer, Data Analyst','graduation':'2027','level':'entry','facts':[{'kind':'experience','organization':'Example Lab','title':'Research Intern','dates':'2025 - 2026','text':'Built Python and SQL tools to process research data.','skills':'Python, SQL','confirmed':True},{'kind':'project','title':'Course project','text':'Developed Java software and used Git for version control.','skills':'Java, Git','confirmed':True},{'kind':'education','text':'B.S. Computer Science, expected 2027','confirmed':True},{'kind':'skill','text':'Kubernetes, imaginary skill','confirmed':False}]}
class Tests(unittest.TestCase):
 def test_intake(self):
  with patch('engine.ai',return_value=None):
   d=intake('Built Python tools','project'); self.assertFalse(d['facts'][0]['confirmed']); self.assertEqual(d['facts'][0]['text'],'Built Python tools')
 def test_source_guard(self):
  with patch('engine.ai',return_value={'facts':[{'kind':'skill','text':'Invented','source':'not present'}]}):
   self.assertEqual(intake('Python')['facts'][0]['text'],'Python')
 def test_roles_and_ranking(self):
  self.assertIn('Software Engineer',[r['title'] for r in roles(P)])
  junior=rank(P,job('Junior Software Engineer 2027','Example','Remote','Python SQL Git Kubernetes','','manual'))
  senior=rank(P,job('Senior Software Engineer 2027','Example','Remote','Python SQL Git Kubernetes','','manual'))
  self.assertGreater(junior['score'],senior['score']); self.assertNotIn('kubernetes',[m.lower() for m in junior['matched']])
 def test_plan_and_pdf(self):
  with patch('engine.ai',return_value=None): plan=resume_plan(P,'Software Engineer','Python SQL')
  self.assertEqual(len(plan['items']),3)
  result=render_resume(P,[{'index':r['index'],'text':'Fake claim not approved'} for r in plan['items']]); raw=base64.b64decode(result['pdf']); pdf=PdfReader(io.BytesIO(raw)); self.assertEqual(len(pdf.pages),1); t=pdf.pages[0].extract_text(); self.assertIn('Python',t); self.assertNotIn('Fake claim',t); self.assertNotIn('imaginary',t)
 def test_demo(self):
  r=search(P,'',True); self.assertTrue(r['demo']); self.assertTrue(all(j['source']=='DEMO' and not j['url'] for j in r['jobs']))
 def test_board(self):
  resp=Mock();resp.json.return_value={'jobs':[{'title':'Software Engineer','location':{'name':'Boston'},'content':'<p>Python</p>','absolute_url':'https://example.com/job'}]}
  with patch('engine.requests.get',return_value=resp):
   r=fetch_board('greenhouse:example'); self.assertEqual(r[0]['description'],'Python')
 def test_upload(self):
  self.assertEqual(extract_upload('resume.txt',b'Career experience'),'Career experience')
 def test_followup(self):
  with patch('engine.ai',return_value=None):
   a=followup(P,[]); b=followup(P,[a['question']]); self.assertNotEqual(a['question'],b['question'])
 def test_empty(self):
  with self.assertRaises(ValueError): resume_plan({'facts':[]})
 def test_overflow(self):
  p={**P,'facts':[{'kind':'experience','text':'Very long detail '*1200,'confirmed':True}] * 10}
  with self.assertRaises(ValueError): render_resume(p,[{'index':i} for i in range(10)])
if __name__=='__main__': unittest.main()
