import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Blastback', '300010', 'CDD',
  """A reaction when Cyrus falls more than 10 feet: he lands without taking falling damage, and every other creature within a 20-foot emanation takes 6d4 bludgeoning damage with a basic Reflex save and is pushed 5 feet on a failure. Every second rank adds 10 feet to the area and 1d4 to the damage.""",
  """Blastback turns a fall into an attack: Cyrus can leap from a balcony or a wall into a group of enemies and land unhurt while damaging everyone around him. It only works when he falls, which needs a height to drop from, its damage is modest for rank 3, and it hits allies near his landing point as well. As protection against falling it overlaps with Gentle Landing. It is a narrow choice that costs his reaction."""),

c('Bottomless Stomach', '000002', 'DCD',
  """Over three actions, a willing creature Cyrus touches gains an extradimensional space in its mouth for an hour, holding up to 10 Bulk of non-living objects, each of up to 1 Bulk, swallowed or spat out with an Interact action. The opening shimmers if anyone looks into the mouth, and everything is disgorged when the spell ends; at rank 5 it lasts 8 hours.""",
  """Bottomless Stomach can carry a whole set of small weapons, tools and documents past a search, more than Iron Gut can, provided no one looks into the carrier's mouth. Larger items such as Aspera do not fit. It is a smuggling tool for a planned infiltration, so a scroll is the most it deserves."""),

c('Bracing Tendrils', '000200', 'CCD',
  """For a minute, force tendrils anchor Cyrus to the ground: attempts to move him use his spell DC if it is higher, effects that would move him without a check must counteract the spell, and he can push a creature that fails to move him 5 feet away. He can still move freely himself.""",
  """Bracing Tendrils protects against being shoved off a ledge, pulled out of position or blown away, which matters against an enemy built around forced movement or on a battlefield with a drop. Most fights involve nothing of the kind, so it is worth a scroll for a fight near a cliff or against such an enemy."""),

c('Burning Trail', '210000', 'DDD',
  """For a minute, Cyrus's companion leaves a trail of magical fire 5 feet high wherever it moves during its first Stride. Creatures that enter or start their turn in the trail take 2d10 fire damage, and it conceals creatures on either side from each other; every second rank adds 1d10.""",
  """Burning Trail works on a familiar, which Cyrus gains at level 9, and could let it draw a line of fire across a battlefield. It costs his two actions plus an action to command the familiar, and it puts the familiar in the middle of the fight, where it is fragile and its loss costs him his witch cantrip. It is not worth a slot."""),

c('Chosen Gravity', '000020', 'CCD',
  """For a minute, a creature within 30 feet can walk on walls and ceilings as though gravity pulled it toward whatever surface its feet touch, and gains +1 to saves and its Fortitude DC against forced movement. At rank 6 it lasts an hour.""",
  """Chosen Gravity lets Cyrus or an ally walk up walls and across ceilings at full speed, which can reach an archer on a balcony or cross a pit. Gecko Grip does much the same from rank 2 and becomes one of his studious spells at level 7, so Chosen Gravity's extra is mainly its use on an ally at range. A scroll covers that."""),

c('Croak Voice', '122000', 'BDD',
  """A creature within 30 feet attempts a Fortitude save, and for a minute on anything but a critical success it must succeed at a DC 5 flat check whenever it uses an auditory action or casts a spell without the subtle trait, or lose the action. On a failure such actions also deal 2d10 mental damage to it, and except on a critical failure it can spend an Interact action to attempt a new save; each rank adds 1d10.""",
  """Croak Voice is a good answer to an enemy spellcaster, because even a successful save leaves it losing one spell in five for a minute unless it spends actions massaging its throat, and a failure also hurts it every time it casts. It targets Fortitude, which is usually a caster's weakest save, has no incapacitation trait and can go into a Spellstrike. Against creatures that neither cast nor speak it does nothing, so it is a spell to prepare when an enemy caster is expected.""",
  change='Even on a successful save, an enemy caster loses one spell in five for a minute, which makes it a strong Fortitude payload against casters.'),

c('Cup of Dust', '002000', 'CDD',
  """A living creature within 30 feet attempts a Fortitude save against a day-long curse of thirst. A success leaves it fatigued for a round, while a failure leaves it fatigued and taking 1d4 damage each hour that cannot be healed until the curse ends; every third rank adds 1d4.""",
  """Cup of Dust can go into a Spellstrike, and a failed save leaves the target fatigued, with −1 to AC and saves, for the rest of the fight and the day. That is a small penalty for a rank-3 slot, and the hourly damage matters only to a prisoner or an enemy the group will meet again. It is a weak debuff in a fight."""),

c('Distracting Chatter', '003000', 'BDD',
  """A creature within 30 feet is surrounded by a din of illusory voices: it is off-guard, takes −2 to auditory Perception checks and must succeed at a DC 5 flat check to use auditory abilities or verbal components, and auditory effects against it can fail. This lasts a round on a successful Will save, 3 rounds on a failure and a minute on a critical failure; at rank 7 it affects five creatures.""",
  """Distracting Chatter makes its target off-guard even on a successful save, which lowers its AC for every ally and turns on Laughing Shadow's extra damage without anyone having to flank. On a failure that lasts three rounds, covering Cyrus's next Spellstrike as well as his allies' attacks. Delivered through a Spellstrike, the Strike itself does not gain from it, but every attack after it does, including his Reactive Strike.

Off-guard is often available from flanking, so it matters most against an enemy that is hard to surround, such as one in a corridor or a flier. The penalty to auditory abilities also hampers enemies that use sound or speech.""",
  change='It makes the target off-guard even on a successful save, and for three rounds on a failure, which helps every attack against it.'),

c('Dividing Trench', '010001', 'CCD',
  """Over three actions, Cyrus digs a trench 5 feet wide, 5 feet deep and up to 15 feet long through soft earth within 120 feet, lasting a minute. Creatures in the trench and outside it have cover from each other, and entering or leaving it costs 5 extra feet of movement; every second rank adds 15 feet of length.""",
  """Dividing Trench gives allies cover in open ground and slows enemies crossing it, which can help hold a position in the field. It takes a whole turn, needs soft earth and lasts only a minute, so it suits a prepared defence more than a fight that has already begun. A scroll covers that."""),

c('Elemental Annihilation Wave', '300010', 'CDD',
  """A 30-foot cone deals 1d6 fire and 3d6 bludgeoning damage with a basic Reflex save. With three actions it also pushes creatures that fail, and knocks down those that critically fail, and by spending three actions on two consecutive turns it becomes a 60-foot cone with a lingering wind; every second rank adds 1d6 fire and 3d6 bludgeoning.""",
  """Elemental Annihilation Wave's two-action version is a long cone that works with Expansive Spellstrike and can reach more enemies than the short cones available at this rank. Its damage is low for rank 3 and grows only every second rank, and the push in the stronger versions moves enemies out of his reach. Rank-3 slots have better area spells."""),
]
