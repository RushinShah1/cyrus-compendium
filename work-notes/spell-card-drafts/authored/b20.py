import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Continual Flame', '000002', 'DDD',
  """Over three actions and with 6 gp of ruby dust, Cyrus makes an object he touches burn with a permanent, heatless flame as bright as a torch. It needs no air and is not affected by water; higher ranks cost more dust.""",
  """Continual Flame gives the group a permanent light that cannot be blown out, which is useful to a human who cannot see in the dark. Everlight does the same on a gemstone that is not used up, and the Light cantrip covers daily needs, so it is not worth a slot or an item."""),

c('Create Food', '000001', 'DDD',
  """Over an hour, Cyrus creates enough bland but nourishing food to feed six Medium creatures for a day, which spoils after a day. Higher ranks feed 12, 50 and 200 creatures.""",
  """Create Food saves the group from carrying rations on a long journey or feeds refugees or prisoners, but rations are cheap and light and Survival can find food in most places. It takes an hour and does nothing else, so it is not worth a slot or an item."""),

c('Dancing Shield', '000300', 'CDD',
  """For as long as Cyrus sustains it, up to a minute, a shield he touches floats around a willing creature within 60 feet and Raises itself to protect that creature each time he casts or sustains the spell. At rank 4 he can also use his reaction to have it Shield Block for the creature, if he has the Shield Block reaction.""",
  """Dancing Shield gives Cyrus or an ally a raised shield's bonus to AC with no hands needed, which would suit someone whose hands are both on Aspera, provided he carries a shield for it. The bonus lasts only while he sustains the spell, so it costs the action he needs for recharging his Spellstrike every round, and its stronger version needs a Shield Block reaction he does not have. Cast on a fragile ally who is being attacked, it is a modest defence for the action spent."""),

c('Dismantle', '000002', 'DCD',
  """An object of 1 Bulk or less in Cyrus's possession that has component parts comes apart into pieces small enough to hide under clothing for a minute, then reassembles in his hands. Using it on a trap usually sets the trap off; it lasts 10 minutes at rank 4 and until his next preparations at rank 6.""",
  """Dismantle lets Cyrus carry a small tool or weapon past a search in pieces, such as a crossbow, a lantern or a set of tools. It does not work on magic items or on objects without parts, and at rank 2 it lasts only a minute, so the object has to be reassembled almost at once. It is a minor smuggling aid that a scroll covers when a plan calls for it."""),

c('Electrostatic Glider', '000020', 'CCD',
  """For a minute, Cyrus can glide as a single move action, descending 5 feet and travelling 25 feet in any direction he chooses. He stays aloft while he spends at least one action gliding each round, and falls if the spell ends in the air.""",
  """Electrostatic Glider lets Cyrus step off a height and cross a chasm or descend safely while moving a long way sideways, which Gentle Landing does not allow. It does not let him rise, each glide costs an action, and it is useful only where there is height to start from. A scroll is enough for the occasions it is needed."""),

c('Elemental Zone', '000100', 'DDD',
  """For a minute, a 20-foot burst within 120 feet is charged with one element, and spells with that elemental trait cast at creatures in it gain +2 to one matching damage type. The bonus is halved for spells that use no slot, such as cantrips, and every second rank adds 1.""",
  """Elemental Zone adds 2 damage to each slotted spell of the chosen element that Cyrus casts into the area, and only 1 to his cantrips. Over a whole fight that is less damage than the rank-2 slot and two actions would have dealt if spent on a damage spell, so it is not worth preparing.""",
  change='Two actions and a slot for +2 damage on later elemental spells, or +1 on cantrips, returns less than a damage spell would.'),

c('Empathic Link', '000001', 'DDD',
  """Over a minute, Cyrus bonds with a willing creature he touches for an hour, so the two of them feel each other's emotions and can communicate feelings up to a mile apart. At rank 4 it links four creatures for 8 hours.""",
  """Empathic Link lets an ally signal fear, pain or calm to Cyrus across a mile, which can tell him when a separated ally is in trouble. It carries no words or location, and Tracing Bond or Message handles coordination better, so it is not worth a slot."""),

c('Empty Pack', '000002', 'CBC',
  """For an hour, every item inside a container of 2 Bulk or less that Cyrus touches becomes invisible, though the container stays visible and the items still have weight and make noise. Someone reaching in can find the items, nothing falls out if the container is upended, and from rank 4 it lasts until his next preparations; it has the subtle trait.""",
  """Empty Pack lets Cyrus carry weapons, documents or stolen goods through a checkpoint in a bag that looks empty to a casual search. A guard who reaches inside can still find them, and the weight is unchanged. It is a planned infiltration tool, so a scroll or wand suits it better than a slot."""),

c('Everlight', '000001', 'DDD',
  """Over three actions, a gemstone worth at least 6 gp that Cyrus touches glows permanently with bright light in a 20-foot radius, in a colour he chooses, until it is broken.""",
  """Everlight gives the group a permanent light source for the price of a cheap gem, which a human who cannot see in the dark will appreciate. The Light cantrip and an ordinary lantern already cover that need, so it is not worth a slot."""),

c('Expeditious Excavation', '010001', 'DDD',
  """Cyrus removes up to a 5-foot cube of loose dirt, sand or gravel that he touches. A Medium or smaller creature standing on it must succeed at a Reflex save or Acrobatics check or fall prone, or fall into the pit on a critical failure; every second rank adds another cube.""",
  """Expeditious Excavation digs a small pit instantly, which can uncover something buried or knock down a creature standing on loose ground. It needs a touch and the right ground, and Trip with Aspera knocks enemies down more reliably. It has too few uses to justify a slot."""),
]
