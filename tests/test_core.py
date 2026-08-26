import unittest
from tool_call_firewall.core import evaluate
P={'tools':{'send_email':{'required':['recipient'],'allowed_arguments':['recipient','amount'],'approval_over':{'amount':1000}}}}
class T(unittest.TestCase):
 def test_allow(self): self.assertEqual(evaluate({'tool':'send_email','arguments':{'recipient':'a@b.com','amount':10}},P)['decision'],'ALLOW')
 def test_approval(self): self.assertEqual(evaluate({'tool':'send_email','arguments':{'recipient':'a@b.com','amount':5000}},P)['decision'],'REQUIRE_APPROVAL')
 def test_deny(self): self.assertEqual(evaluate({'tool':'shell','arguments':{}},P)['decision'],'DENY')
if __name__=='__main__': unittest.main()
