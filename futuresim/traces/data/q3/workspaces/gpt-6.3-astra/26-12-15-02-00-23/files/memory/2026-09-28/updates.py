"""Subjective scenario weights for the last four open questions.
News sources and interpretation are documented in notes.md."""
import numpy as np
def mix(a,weights):
    a=np.array(a)
    assert np.allclose(a.sum(1),1) and np.isclose(sum(weights),1)
    return np.average(a,axis=0,weights=weights)
def norm(a):
    a=np.asarray(a)
    return a/a.sum()

# AFP Sep 28 uses more definitive language than Sep 24. Could be recycled
# reporting, some new sourcing, or a strong signal. Retain the recent EFE
# report. Do not assign blame for the Tangier investigation to candidates.
p=np.array([.471,.467,.039,.012,.006,.005])
pm=mix([p,norm(p*[1.55,.93,.95,.90,.96,1]),norm(p*[2.95,.8,.71,.64,.79,1])],[.33,.474,.196])
print('Lekjaa El Mansouri Midaoui Bensaid Ouahbi remaining',pm.round(4))

# Korea Times Sep 28 confirms the opponent and Sep 30 semifinal. Its report
# puts the final on Oct 3. Allow for date errors and an upset in the semi.
# Vary strength and how much the adjudication date tells us about the round.
def path(korea,late):
    return norm([korea,(1-korea)*late])
rounds=mix([path(.70,.65),path(.785,.116),path(.838,.018)],[.093,.361,.546])
# Finalist from other half and chance of a China title if they get through.
final=[.528,.405,.067]
pwin=[.677,.716,.531]
exit_probs=np.multiply(final,pwin)
print('South Korea, Uzbekistan, Japan, North Korea, China gold',
      np.r_[rounds[0],rounds[1]*exit_probs,rounds[1]*(1-sum(exit_probs))].round(4))

# The state high court has denied relief. One named remaining route,
# U.S. Supreme Court, with risk of new federal proceedings or last-minute
# changes. The market asks which court granted a stay and only accepts a
# court name. Separate the remaining mass in case no order qualifies.
court=mix([[.906,.022,.014,.012,.003,.043],
           [.583,.174,.115,.049,.008,.071],
           [.354,.114,.076,.279,.037,.14]],[.636,.279,.085])
print('SCOTUS Sixth district state supreme chancery remaining',court.round(4))
