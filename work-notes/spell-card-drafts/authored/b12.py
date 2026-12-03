import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Artistic Recollection', '000002', 'C--',
  """A cantrip that paints a sketchbook-sized picture, in the style of a pastel oil painting, of a person, place or object Cyrus has seen in person or studied closely. The picture appears on a blank surface he touches and vanishes after a minute.""",
  """Artistic Recollection gives Cyrus a likeness to show when asking after someone, such as a suspect he glimpsed, a missing person or a building he needs a guide to find. That is a real help in an investigation, but the picture lasts only a minute and the need comes up only now and then. It is worth a cantrip slot on a day spent tracking someone through a city, and not otherwise."""),

c('Bullhorn', '000001', 'D--',
  """For 10 minutes Cyrus's voice carries clearly to everyone within 500 feet, whatever the background noise, though walls still block it. He gains +1 to Coerce and to Perform at a large venue; higher ranks extend the range.""",
  """Bullhorn lets Cyrus address a crowd, a battlefield or a group spread across a wide area. Everyone hears him, including enemies, so it is no use for coordinating a plan, and the bonus to Coerce is small. It is worth a cantrip slot only on a day when he expects to speak to a large gathering."""),

c('Create Earthen Facsimile', '000001', 'D--',
  """A cantrip that shapes a handful of soil into a small, simple figurine for 10 minutes. The figurine is brittle and crumbles under pressure or when the spell ends.""",
  """Create Earthen Facsimile makes a crude model that cannot bear any weight or be used as a tool, so its only use is illustration, such as a quick model of a building's layout while planning. A sketch does the same, so it is not worth a cantrip slot."""),

c('Deep Breath', '000101', 'D--',
  """With one action Cyrus takes a breath he can hold for 10 minutes, without losing air when he is hit, though speaking or casting a spell uses it all. At rank 2 it lasts an hour and speaking costs only 10 minutes of air, and at rank 4 it lasts 8 hours.""",
  """Deep Breath lets Cyrus hold his breath through a short dive, a cloud of smoke or an inhaled poison. From level 3 the heightened version lets him keep casting while holding his breath, at a cost of 10 minutes of air each time. Water Breathing covers longer trips underwater, and the moments when he must hold his breath are rare, so it seldom earns one of his five cantrip slots."""),

c('Detect Metal', '000001', 'D--',
  """A cantrip that tells Cyrus whether there are metal objects, veins or deposits within 30 feet, ignoring metal he already knows about. Illusions of a lower rank do not hide metal from it, and from rank 3 it also identifies the type of metal.""",
  """Detect Metal can reveal a hidden weapon on a guest, a metal trap mechanism or a concealed safe. Detect Magic and ordinary searching find most of what matters, and the spell gives no location beyond the area, so it is not worth a cantrip slot."""),

c('Draw Moisture', '000001', 'D--',
  """A cantrip that draws up to a pint of water from an object within 10 feet, drying small objects at once. In humid places it can also condense a few cups of drinking water from the air.""",
  """Draw Moisture dries a soaked book, map or garment, which can save a document from ruin. That is a rare need, and it has no use in a fight, so it is not worth a cantrip slot."""),

c('Elemental Counter', '000300', 'C--',
  """A reaction cantrip when Cyrus or a creature within 60 feet saves against, or is targeted by, a spell with the earth, fire, metal, plant, water or wood trait. He gives up a prepared slot holding a spell of the countering element, such as a water spell against fire, and attempts to counteract the triggering spell at that slot's rank.""",
  """Elemental Counter can cancel an enemy's elemental spell for everyone it would have affected. Water counters fire, which is the pairing most likely to arise, and Briny Bolt is a water spell he often prepares, so a slot holding it can stop a fire spell up to one rank higher than the slot on a successful check. It does nothing against cold, electricity, acid or sonic spells, and against the other elements it needs the right spell prepared that day. It costs his reaction, which he wants for Reactive Strike, a prepared slot and one of his cantrips, so it is worth preparing only when enemy casters who use fire are expected.""",
  flag='This spell already has a card in spell_evals9.py with the same ratings and grade, so its list entry is a duplicate; this draft agrees with that card, and one of the two should be removed.',
  drop='It already has a card graded C, so this draft is not used.'),

c("Frost's Touch", '000001', 'D--',
  """A cantrip that cools an object within 30 feet or forms a crude, fragile ice object that cannot be used as a tool or weapon. From rank 3 it can create simple rigid ice objects of up to 1 Bulk and level 1, with larger and higher-level objects at ranks 5, 7 and 9.""",
  """Frost's Touch is granted by the gelid shard, an artifact that is plunged into its bearer's heart, and it has no tradition of its own, so Cyrus can only cast it by taking on that artifact. Its heightened versions could make simple tools from ice, but the spell does not make clear whether those objects work as tools, and the base version says they do not. It is not a cantrip he can realistically learn.""",
  flag='The spell belongs to the gelid shard artifact and has no tradition, so it is not normally available to Cyrus.'),

c('Glamorize', '000001', 'D--',
  """For an hour Cyrus alters a small detail of his appearance, such as hair, cosmetics or nails, or adds a small effect around himself, such as flattering light or a chime when he smiles. The GM may grant +1 to some tasks, such as Impersonate or Perform.""",
  """Glamorize can polish Cyrus's appearance before a court audience, and the GM may give a small bonus for it, but it does not disguise him and its effect on a negotiation is at the GM's discretion. It is not worth a cantrip slot."""),

c('Illuminate', '000001', 'D--',
  """With one action Cyrus lights every non-magical fire-based light source within 30 feet, such as candles, lamps and sconces, or within a smaller area he chooses. A creature holding a light source can attempt a Reflex save to snuff it; each rank adds 10 feet to the area.""",
  """Illuminate can light up a dark hall in an instant, which helps a human who cannot see in the dark, provided the room already has lamps or candles. Light does more in most places, since it needs nothing to work with, so Illuminate is not worth a cantrip slot."""),
]
