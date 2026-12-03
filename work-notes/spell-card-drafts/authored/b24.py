import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Persistent Servant', '000001', 'DDD',
  """Over a minute, Cyrus creates a phantasmal servant that repeats one simple chore within a 60-foot burst until his next daily preparations, such as sweeping or tidying objects into a bin. It needs no sustaining but cannot leave the area, use judgement or do anything useful during an encounter.""",
  """Persistent Servant keeps a camp or a lodging tidy. That is not a problem the group needs magic for, so it is not worth a slot or an item."""),

c('Phantom Crowd', '010001', 'CCD',
  """For as long as Cyrus sustains it, up to 10 minutes, a packed illusory crowd fills a 10-foot square within 60 feet, facing him and loudly agreeing with whatever he says. Anyone who touches or examines it can disbelieve it, and it is difficult terrain for those who have not; each rank adds another square.""",
  """Phantom Crowd can give a speech the look of popular support, cover a door with bodies or make a street look busy enough to hide in. It grants no bonus to Diplomacy by its wording, so its social effect depends on how the GM reads a cheering crowd, and anyone who looks closely can see through it. Sustaining it costs an action each round. A scroll for a planned public scene is the most it deserves."""),

c('Piercing Jet', '300000', 'CDD',
  """A jet of water within 30 feet makes a spell attack for 4d6 piercing damage, doubled on a critical hit, ignoring the target's Hardness if it is 4 or lower. Each rank adds 2d6 and 2 to the Hardness it ignores.""",
  """Piercing Jet is a plain attack spell that a Spellstrike delivers with Aspera's attack roll, with damage that keeps pace with the better attack spells at each rank. Its only extra is ignoring a little Hardness, which matters when breaking an object. Briny Bolt deals the same damage and blinds on a hit, so Piercing Jet is worth a slot only for physical damage against an enemy that resists water or bludgeoning."""),

c('Radiant Field', '002001', 'CCD',
  """Over three actions, Cyrus fills a 20-foot burst within 120 feet with bright light for a minute, suppressing magical darkness of the same rank or lower. Creatures with light blindness that it blinds must keep attempting Fortitude saves at the start of their turns or stay blinded for a round; at rank 4 it also conceals creatures in the area from those outside.""",
  """Radiant Field lights up a battlefield and counters darkness spells, and against creatures with light blindness, such as many underground dwellers, it can keep them blinded. It takes a whole turn and works only against those particular enemies or effects, so a scroll for a fight underground is the right way to carry it."""),

c('Retrieving Hook', '000030', 'CDD',
  """With one action, a magical hook pulls a creature or small unattended object within 15 feet toward Cyrus on a Fortitude save: 5 feet on a success, to a space beside him on a failure, and off-guard for a round as well on a critical failure. A willing ally or an object fails automatically; at rank 5 the range is 30 feet.""",
  """Retrieving Hook can pull an ally out of danger for a single action, or drag an enemy caster or archer into Aspera's reach. Pulling an enemy right next to Cyrus is not ideal for a reach fighter, who would rather it stood two squares away, and the forced movement does not provoke Reactive Strike. It can go into a Spellstrike since it uses a save, but Acid Grip moves an enemy where he chooses and further. It is a narrow rescue tool."""),

c('Rubble Step', '010000', 'DDD',
  """For a minute, a willing creature Cyrus touches leaves a trail of rubble for 2 rounds, turning each space it leaves into difficult terrain while it is on the ground. At rank 4 it leaves the trail for a minute.""",
  """Rubble Step slows pursuers following a fleeing ally, but only along the ally's own path and only for two rounds of movement. Cyrus wants enemies to come to him, not to be slowed behind someone else, so it has little use for him."""),

c('See Invisibility', '000003', 'CCC',
  """For 10 minutes, Cyrus can see invisible creatures and objects as translucent shapes, which are concealed to him rather than hidden. At rank 5 it lasts 8 hours.""",
  """See Invisibility lets Cyrus target an invisible enemy with only a one-in-five chance to miss, which matters a great deal against an invisible caster or assassin. See the Unseen does the same for creatures and also reveals incorporeal creatures behind surfaces and helps him see through illusions, so this legacy version is the weaker of the two. A scroll covers it when the threat is known."""),

c('Shape Wood', '000001', 'DDD',
  """Cyrus reshapes an unworked piece of wood of up to 20 cubic feet into a rough shape of his choice. It cannot create fine details or moving parts, or make the wood more valuable.""",
  """Shape Wood can produce a crude plank, wedge or club from a log, which a group with an axe can usually manage. It does nothing in a fight, so it is not worth a slot or an item."""),

c('Shift Perspective', '000002', 'CCD',
  """Cyrus throws an object of light Bulk or less to a spot he can see within 120 feet, and for a minute he can see in all directions from where it lands. Sustaining the spell switches between that view and his own.""",
  """Shift Perspective lets Cyrus look over a wall, around a corner or into a courtyard by throwing a coin there, without exposing himself. It needs line of sight to the landing spot and lasts only a minute, so it suits a quick look before an assault. A scroll covers that need."""),

c('Slough Skin', '000101', 'DCD',
  """For an hour, Cyrus constantly sheds his outer skin. The flat check to end persistent damage that coats the skin, such as most acid, drops to 5, he gains +2 to his first save against contact poisons and gets new saves with +2 against other effects that depend on contact with his skin, but anyone Tracking him gains +2.""",
  """Slough Skin protects only against persistent acid, contact poisons and other effects that cling to the skin, which come from a narrow group of enemies such as oozes and some dragons. It does not help against grabs. Against such an enemy a scroll read beforehand is enough, so it is not worth a slot.""",
  change='It only helps against persistent acid, contact poisons and similar effects on the skin, not against grabs, which is too narrow for a slot.'),
]
