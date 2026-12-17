import sys, unittest
sys.path.insert(0,"src")
from lab import Lab
class T(unittest.TestCase):
 def test_refund_once(self):
  l=Lab(); l.authorize("a","10"); self.assertEqual(l.settle_or_refund("a",False),"refunded"); self.assertEqual(l.settle_or_refund("a",False),"already_refunded"); self.assertEqual(str(l.balance),"500.00")
 def test_idempotent_auth(self):
  l=Lab(); l.authorize("a","10"); l.authorize("a","10"); self.assertEqual(str(l.balance),"490.00")
 def test_circuit(self):
  l=Lab(); l.circuit_open=True; self.assertEqual(l.authorize("a","10"),"queued_offline")
 def test_unlock_fallback(self): self.assertIn("manual",Lab().unlock_card(False))
 def test_biometric_fallback(self): self.assertIn("assisted",Lab().biometric(False))
 def test_revoke(self): self.assertEqual(Lab().revoke_virtual_cards()["virtual-1"],"revoked")
 def test_mask(self): self.assertTrue(Lab.mask_cpf("12345678901").startswith("***"))
if __name__=="__main__": unittest.main()
