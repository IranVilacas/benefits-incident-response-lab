from lab import Lab
l=Lab(); print(l.authorize("tx1","112.16")); print(l.settle_or_refund("tx1",False)); print(l.settle_or_refund("tx1",False)); print("saldo",l.balance); print(l.revoke_virtual_cards())
