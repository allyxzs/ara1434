import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","src"))
from radio_notebook.core import band_for, plan, demo, grafico_svg
from radio_notebook.web import PAGE
from radio_notebook.server import make_server
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_bands(self):
        self.assertEqual(band_for(1420.4)["band"],"L"); self.assertEqual(band_for(5000)["band"],"C")
        self.assertEqual(band_for(22235)["band"],"K"); self.assertEqual(band_for(50)["band"],"outside")
    def test_wavelength_resolution(self):
        r=plan([{"target":"HI","freq_mhz":1420.4,"dish_m":25,"minutes":60}])["observations"][0]
        self.assertAlmostEqual(r["wavelength_m"],0.211,places=3); self.assertGreater(r["resolution_arcsec"],1000)
        self.assertTrue(r["protected_warnings"])
    def test_totals_and_invalid(self):
        d=demo(); self.assertEqual(d["summary"]["targets"],5); self.assertEqual(d["summary"]["total_minutes"],345)
        with self.assertRaises(ValueError): plan([])
        with self.assertRaises(ValueError): plan([{"freq_mhz":0,"dish_m":25}])
    def test_grafico_deterministic(self): self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("HI galaxy",grafico_svg())
class I18n(unittest.TestCase):
    def test_page_trilingual(self):
        for token in ['data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1434-lang"]: self.assertIn(token,PAGE)
        m=re.search(r"const I18N=(\{.*?\});\nlet lang",PAGE,re.S); data=json.loads(m.group(1))
        self.assertEqual(set(data),{"en","pt","es"})
        self.assertEqual(set(data["en"]),set(data["pt"])); self.assertEqual(set(data["en"]),set(data["es"]))
    def test_readmes_link(self):
        for fn in ["README.md","README.pt-BR.md","README.es.md"]:
            text=open(os.path.join(ROOT,fn),encoding="utf-8").read()
            for other in ["README.md","README.pt-BR.md","README.es.md"]: self.assertIn(other,text)
class Server(unittest.TestCase):
    def test_health_demo_plan(self):
        srv=make_server(0); port=srv.server_address[1]
        threading.Thread(target=srv.serve_forever,daemon=True).start()
        try:
            health=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(health,{"ok":True,"agente":"ara1434","porta":14340})
            self.assertEqual(json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))["summary"]["targets"],5)
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/plan",data=b'{"observations":[{"target":"x","freq_mhz":5000,"dish_m":10,"minutes":5}]}',headers={"Content-Type":"application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["observations"][0]["band"],"C")
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
