import hashlib, threading
from decimal import Decimal

class Lab:
    def __init__(self, balance="500.00"):
        self.balance=Decimal(balance); self.lock=threading.Lock()
        self.holds={}; self.refunds=set(); self.cards={"virtual-1":"active"}
        self.circuit_open=False; self.audit=[]
    def _log(self,msg):
        prev=self.audit[-1] if self.audit else "0"
        self.audit.append(hashlib.sha256((prev+msg).encode()).hexdigest())
    def authorize(self,tx,amount):
        with self.lock:
            if self.circuit_open: return "queued_offline"
            if tx in self.holds: return self.holds[tx]["status"]
            amt=Decimal(amount)
            if amt<=0 or amt>self.balance: return "declined"
            self.balance-=amt; self.holds[tx]={"amount":amt,"status":"held"}; self._log(tx); return "held"
    def settle_or_refund(self,tx,merchant_confirmed):
        with self.lock:
            h=self.holds.get(tx)
            if not h: return "unknown"
            if merchant_confirmed: h["status"]="settled"; return "settled"
            if tx in self.refunds: return "already_refunded"
            self.refunds.add(tx); self.balance+=h["amount"]; h["status"]="refunded"; self._log("refund"+tx); return "refunded"
    def unlock_card(self,auto_ok):
        return "unlocked_auto" if auto_ok else "unlocked_manual_audited"
    def biometric(self,face_ok):
        return "approved" if face_ok else "assisted_validation_queue"
    def revoke_virtual_cards(self):
        for k in self.cards: self.cards[k]="revoked"
        self.cards["virtual-2"]="active"; self._log("rotate"); return dict(self.cards)
    @staticmethod
    def mask_cpf(cpf): return "***.***.***-"+cpf[-2:]
