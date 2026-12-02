import sys; sys.path.insert(0,'.')
from render import doc, deck
import plan
open('marktplan-doc.html','w').write(doc("Marktplan Pam & Sam",plan.P,"marktplan"))
open('marktplan-deck.html','w').write(deck("Marktplan Pam &amp; Sam",plan.P,"marktplan"))
print("ok")
import onderzoek
open('onderzoek-doc.html','w').write(doc("Onderzoek Pam & Sam",onderzoek.R,"onderzoek"))
open('onderzoek-deck.html','w').write(deck("Onderzoek Pam &amp; Sam",onderzoek.R,"onderzoek"))
print("ok2")
import kort
open('kort-deck.html','w').write(deck("Pam &amp; Sam bij werkgevers",kort.K,"bij werkgevers"))
open('kort-doc.html','w').write(doc("Pam & Sam bij werkgevers",kort.K,"bij werkgevers"))
print("ok3")
