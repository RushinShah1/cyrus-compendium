import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Hypnotic Pattern', '030000', 'BDD',
  """For as long as Cyrus sustains it, up to a minute, a 10-foot burst of shifting colours within 120 feet dazzles every creature inside it. A creature in it when it is cast, entering it, ending its turn in it or examining it attempts a Will save and is fascinated on a failure, and also cannot use reactions on a critical failure.""",
  """Hypnotic Pattern works as Hypnotize does: it dazzles everything inside it with no save and can hold weaker enemies fascinated, which keeps guards or reinforcements out of a fight. It can go into a Spellstrike through Expansive Spellstrike, since it targets Will. Keeping it in place costs an action each round, and fascination ends when the creature is attacked, so it suits holding back enemies the group is not fighting yet. Unlike Hypnotize, it lacks the subtle trait, so anyone watching can tell it was cast."""),

c('Inertia Lock', '000002', 'DCD',
  """An object of 2 Bulk or less that Cyrus is holding stays exactly where he releases it, even in midair, for a minute, until the spell ends or the object breaks. A creature can move it up to 10 feet with an Athletics check against his spell DC, after which it locks again; it lasts 8 hours at rank 5 and permanently at rank 7.""",
  """Inertia Lock fixes an object in place, which can anchor a rope in midair, wedge a door, hold a pole as a step or keep a trapdoor from opening. It is a flexible tool for an obstacle, but it does nothing in a fight and the need is rarely urgent. A scroll covers the occasional use."""),

c('Insect Form', '200010', 'DDD',
  """Cyrus transforms into a Medium insect battle form for a minute, such as a beetle, mantis, scorpion, spider or ant, with its own AC, temporary Hit Points, attacks and senses. At ranks 4 and 5 the form is Large or Huge with reach and stronger attacks.""",
  """Insect Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade, and he cannot cast spells. Its fixed attack bonus soon falls behind his own, and everything his fighting depends on stops working while he is in it."""),

c('Instant Parade', '000002', 'DCD',
  """For 10 minutes, an illusory parade of dozens of noisy performers surrounds Cyrus in a 10-foot emanation and moves with him, letting him and others Hide and Sneak within the crowd. With two actions he can send it off in a direction, and it travels 100 feet before vanishing.""",
  """Instant Parade lets the group move through a street hidden inside a crowd, or send the crowd one way while they slip off another. A parade appearing out of nowhere draws attention to itself, and anyone who disbelieves it sees everyone inside, so it suits a chase or a distraction more than a quiet infiltration. A scroll is the most it deserves."""),

c('Invent Code', '000002', 'CCC',
  """Over three actions, Cyrus and up to three willing creatures within 30 feet gain a newly invented language for 8 hours, which they can speak, read and write and which sounds like nonsense to everyone else. Recasting it for the same group restores their earlier codes.""",
  """Invent Code lets Cyrus and his allies plan openly in a court, a tavern or a prison without being understood, and write notes that no one else can read. It covers only four people, so one member of the group is left out, and the code itself marks them as a group with something to hide. It suits a day of public intrigue, for which a scroll or wand is enough."""),

c('Iron Rain', '520000', 'BDD',
  """Daggers rain down on a 20-foot burst within 60 feet, dealing 6d4 piercing damage and 3 persistent bleed damage with a basic Reflex save, and leave the ground littered with knives that make it difficult terrain for a minute. Each rank adds 2d4 and 1 to the bleed.""",
  """Iron Rain matches Fireball's damage over the same area once the bleed is counted, and leaves the area difficult terrain for a minute, which slows enemies trying to reach his allies. Piercing damage also avoids the fire resistance that so often blunts Fireball. The burst is too large to place through Expansive Spellstrike without catching himself and his allies, so it is cast directly at a group before the two sides meet, and undead and constructs ignore the bleed.""",
  change='It matches Fireball\'s damage over the same area and adds difficult terrain, which makes it as good a choice for the same role.'),

c('Lotus Walk', '000020', 'DDD',
  """For a minute, plants bloom under Cyrus's feet, letting him walk on water and other liquids and leaving a trail of lily pads that can bear one Medium creature per square until the end of his next turn. At ranks 4 and 6 it lasts longer and the trail persists.""",
  """Lotus Walk helps only where there is water to cross, which rarely matters, and Water Walk does the same job for several allies. It is not worth a slot."""),

c('Meld into Stone', '000002', 'DDD',
  """Cyrus merges with an adjacent block of stone large enough to hold him and his gear for 10 minutes, hearing but not seeing outside it, and able to cast spells that need no line of effect beyond the stone. Significant damage to the stone expels him and deals 10d6 damage to him.""",
  """Meld into Stone hides Cyrus inside a wall or a boulder, which can help him evade pursuit or wait out a patrol. One with Stone does the same and can also turn him into a stone for 8 hours, so there is no reason to prefer this legacy version."""),

c('Mind of Menace', '002200', 'CCB',
  """Over 10 minutes, Cyrus prepares a ward lasting 24 hours that gives him a single reaction when a creature he can see uses a mental effect on him. The creature attempts a Will save: on a failure it is frightened 2 and he gains +2 against the effect, and on a critical failure he is unaffected by it.""",
  """Mind of Menace gives Cyrus a day-long defence against the mental magic that powerful enemies use to dominate, confuse or terrify, and it frightens the attacker when it works. It costs his reaction when it triggers, and a successful save gives him nothing. Because it lasts a day and is cast in the morning, a wand is the natural way to carry it, so that it costs no slot on the days when mental attacks are expected."""),

c('Nothing Up My Sleeve', '000002', 'DCD',
  """Over three actions, Cyrus creates an extradimensional space in each sleeve for an hour, each holding up to 1 Bulk of non-living objects that only he can perceive or reach. He can store or draw an object with an Interact action and place a palmed object straight into a sleeve.""",
  """Nothing Up My Sleeve lets Cyrus carry small weapons, scrolls or documents through a search unseen, since no one else can find the spaces. It holds only a little and lasts an hour, so it is a smuggling tool for a planned infiltration that a scroll covers."""),
]
