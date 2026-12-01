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
