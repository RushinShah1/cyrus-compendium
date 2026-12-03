import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Animate Rope', '010002', 'DCD',
  """Cyrus animates up to 50 feet of rope within 100 feet for as long as he sustains the spell, up to a minute, giving it two commands when he casts it and one each time he sustains it. It can crawl 10 feet along any surface, tie or untie knots, tie itself around an object or willing creature, or try to bind a creature's legs with a spell attack against its Reflex DC, reducing its Speed; every second rank adds range and rope.""",
  """Animate Rope can send a rope crawling up a wall and tie it around something at the top, which gets a group up a cliff without anyone climbing first, or untie a captive from a distance. In a fight, binding a creature only reduces its Speed and a standard rope is easily broken, and each command costs an action. Its uses outside a fight are real but occasional, so a scroll is the most it deserves."""),

c('Bone Shield', '000200', 'DDD',
  """Cyrus forms a shield of bone in a free hand for as long as he sustains the spell, up to a minute, raising it when he casts or sustains the spell for +2 to AC. He can Shield Block with it, but it has only Hardness 3, or 5 against piercing and slashing, and 1 Hit Point, and it reforms when he next sustains the spell; every second rank adds 3 Hardness.""",
  """Bone Shield needs a free hand, and Aspera occupies both of his. Letting go of Aspera to hold the shield would leave him unable to Strike until he spent an action regripping, so the spell works against everything his fighting relies on. The Shield cantrip gives a smaller bonus with no hand needed."""),

c('Breadcrumbs', '000001', 'DDD',
  """Over a minute, Cyrus makes a willing creature leave a glittering trail wherever it goes for an hour, or 8 hours at rank 2 and until his next daily preparations at rank 3. The trail shows where it went but not the direction or order.""",
  """Breadcrumbs keeps a group from getting lost in a maze, a cave system or a featureless wilderness, and shows where a scout went so the others can follow. Chalk marks and Survival handle most of those needs, and the trail is as visible to enemies as to allies, so it is not worth a slot or an item."""),

c('Buoyant Bubbles', '000101', 'DDD',
  """With one action, foam clings to a creature within 30 feet for a minute so that it floats in water and other liquids, and a sinking creature rises back to the surface over a round. A creature that wants to dive must succeed at a Fortitude save; at rank 4 it affects five creatures.""",
  """Buoyant Bubbles saves someone who is drowning, such as an armoured ally who has fallen into deep water, and can keep an enemy from diving out of reach. It matters only in or near water, and a rope or Water Breathing handles most of those situations, so it is not worth a slot."""),

c('Camel Spit', '202000', 'CDD',
  """Cyrus changes his throat so that he can spit at a creature within 15 feet as he finishes casting and with a single action on each later turn, up to three spits in a minute. Each is a ranged spell attack dealing 1d6 acid damage and dazzling the target for a round on a hit, with double damage and 1 persistent acid damage on a critical hit; each rank adds 1d6.""",
  """Camel Spit's first spit is part of the casting, so it can go into a Spellstrike, using Aspera's attack roll and dazzling the target on a hit. The later spits each cost an action and use his spell attack modifier. The damage is very low, and a dazzled enemy misses only one attack in five, while Briny Bolt blinds on a hit for the same slot. It is a weak choice for a rank-1 slot."""),

c('Cinder Scribe', '000001', 'DDD',
  """Cyrus writes a message with a quill of magical flame on an object that can withstand fire; the writing vanishes and reappears for a minute whenever the object is thrust into a roaring fire. It lasts 24 hours, a year and a day at rank 2, and permanently at rank 4.""",
  """Cinder Scribe hides a message on an object, such as a sword or a plate, where only someone who knows to put it in a fire will read it. That suits a long-running intrigue, but ordinary codes and invisible ink serve the same purpose, so it is not worth a slot or an item."""),

c('Cradle Aloft', '000001', 'DDD',
  """With one action, an object of 2 Bulk or less that Cyrus is holding floats beside him for a minute when he lets go, following him as he moves. He can retrieve it as a free action on his turn, while another creature within reach can try to snatch it with an Athletics check against his spell DC.""",
  """Cradle Aloft could let Cyrus let go of Aspera to use a scroll or a potion and take it back without spending an action. Casting the spell costs the action that the free retrieval saves, so it gains him nothing on that turn, and while Aspera floats any enemy beside him can try to take it. It is not worth a slot."""),

c('Create Water', '000001', 'DDD',
  """Cyrus creates 2 gallons of water in his cupped hands. If no one drinks it, it evaporates after a day.""",
  """Create Water keeps a group supplied on a journey through dry country. Waterskins and Survival usually cover that need, and it does nothing else, so it is not worth a slot or an item."""),

c('Dome of Tranquility', '000003', 'CBC',
  """Over a minute, Cyrus creates a 30-foot dome for an hour that stops sound passing in either direction, so those inside cannot hear the outside and vice versa. It does not block sight, and anything larger than 1 Bulk passing through disperses it; it lasts 8 hours at rank 3 and a day at rank 5.""",
  """Dome of Tranquility keeps a conversation private from listeners outside it, which suits the negotiations and planning that Cyrus leads. It can also hide the noise of a short fight from guards in the next room, as long as no one walks in or out. Its uses are planned in advance, so a scroll or wand serves better than a slot."""),

c('Equal Footing', '022000', 'CDD',
  """A creature within 30 feet whose land Speed is greater than Cyrus's attempts a Will save. On a success it is clumsy 1 and takes −10 feet to its Speeds until the end of his next turn; on a failure it is clumsy 1 and takes −15 feet for a minute and can gain no bonuses to Speed, and on a critical failure it is clumsy 2.""",
  """Equal Footing has a useful effect even on a successful save, since clumsy lowers AC and the Reflex DC that his Trip targets, and it can go into a Spellstrike. It only works on a creature faster than Cyrus, though, and in Arcane Cascade Laughing Shadow makes him faster than most enemies. Against a swift skirmisher or a mounted foe it is a good choice, and against anything else it has no target."""),
]
