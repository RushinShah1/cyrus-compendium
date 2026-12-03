import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Fashionista', '000001', 'DDD',
  """For an hour, a willing creature within 30 feet is dressed in showy clothes in the height of local fashion, though its weapons and armour look unchanged. It gains +1 to Deception checks to Make a Distraction, rising by 1 every second rank.""",
  """Fashionista can dress Cyrus or an ally for a ball or a court audience at a moment's notice, which might matter when the group arrives in travelling clothes. It does not disguise anyone, and its bonus applies to a single narrow use of Deception. Ordinary good clothes do the same job, so it is not worth a slot or an item."""),

c('Fishing Spot', '000001', 'DDD',
  """Over 10 minutes, Cyrus conjures a rod and a pool and catches a random magical fish. Cooked and eaten within the hour, it gives one creature +2 to one kind of skill check for an hour, depending on the fish.""",
  """Fishing Spot takes forty minutes of fishing and cooking to give one creature a bonus that the dice choose, which may or may not be relevant to the hour that follows. It feeds only one creature and the bonus rarely matches the task at hand, so it is not worth a slot or an item."""),

c('Flashy Disappearance', '000020', 'CDD',
  """In a puff of smoke, Cyrus becomes invisible to visual senses and Strides. If he ends with cover or concealment, he attempts to Hide with +2; the invisibility then ends.""",
  """Flashy Disappearance lets Cyrus move without being seen, so enemies cannot easily make reactions against him as he leaves, and he may end hidden. Laughing Shadow's speed and Dimensional Assault already give him ways to reposition, and from level 10 Dimensional Disappearance makes each teleport end with him invisible, which does the same job better. It is a rank-1 escape that he rarely needs."""),

c('Fold Metal', '000003', 'CBC',
  """For 10 minutes, Cyrus folds an unattended metal object of up to 5 Bulk into a smooth ball the size of an egg, which reverts when he dismisses the spell, when the duration ends or if it touches water or fire. Observers can attempt a Perception check against his spell DC to suspect it is not what it seems; at rank 3 it lasts an hour.""",
  """Fold Metal is a way to smuggle arms and armour past a search. A sword, a shield or a suit of metal armour becomes an egg-sized ball that can be carried in a pocket and restored on the far side, and a magic item keeps its aura but cannot be worn or activated while folded. That fits the infiltrations Cyrus plans, where the group has to arrive unarmed and fight soon after.

The ball does not hide its magic from detection, and an alert guard may notice something odd about it. The need comes with a plan, so a scroll or a wand is the best way to have it.""",
  change='It turns weapons and armour into small metal balls for smuggling, which is a real infiltration tool rather than a mundane job.'),

c('Forge', '500001', 'ADD',
  """Cyrus superheats a creature or an unattended metal object within 30 feet, dealing 3d6 fire damage with a Fortitude save, with half on a success and none on a critical success. A metal object's Hardness drops by the damage dealt until the end of his next turn, and a metal creature that critically fails gains weakness to physical damage; each rank adds 2d6.""",
  """Forge is one of the best Fortitude payloads Cyrus can put into a Spellstrike at low level. It deals 3d6 fire damage at rank 1 and adds 2d6 every rank after, so it stays above the usual damage for its rank, and as a save spell it still works when the Strike misses. Fire also exploits the commonest weakness among undead, trolls and plant creatures.

It can also soften a metal door, chain or lock so that his Strikes break through it, and against metal creatures a critical failure leaves them weak to his own physical damage. It deserves a low slot whenever Fortitude is the target's weaker defence.""",
  change='It is a strong Fortitude damage spell that adds 2d6 a rank, not a smithing tool as the old reason said.'),

c('Gloom Mantle', '000200', 'CDD',
  """With one action, shadow wraps around Cyrus for as long as he sustains the spell, up to a minute, making him concealed until the end of his next turn each time he casts or first sustains it. The concealment cannot be used to Hide or Sneak and is lost in bright light.""",
  """Gloom Mantle makes attacks against Cyrus miss one time in five, which helps a front-line fighter, but it costs an action every round, the action he needs for recharging his Spellstrike. It also fails in bright light. Blur gives the same concealment for a minute without sustaining from a rank-2 slot, and becomes a studious spell at level 7, so Gloom Mantle only fills the gap before he has rank-2 slots."""),

c('Groom Companion', '000001', 'DDD',
  """For 8 hours, Cyrus's companion or eidolon is cleaned, trimmed and kept free of dirt, gaining +1 to Performance checks. At the GM's discretion it may be admitted to places that would not normally allow animals.""",
  """Groom Companion works on a familiar, which Cyrus gains from the Witch Dedication at level 9, but its only effect is a tidy appearance and perhaps entry to a fine establishment. Familiars are small enough to be carried in most places anyway, so it is not worth a slot."""),

c('Hippocampus Retreat', '200020', 'DDD',
  """While mostly or wholly submerged, Cyrus makes a melee spell attack against a creature within 10 feet for 2d6 bludgeoning damage, then Swims 30 feet with +2 to AC against reactions the movement triggers. Each rank adds 1d6.""",
  """Hippocampus Retreat works only when Cyrus is underwater, where he rarely fights. In that situation it combines a modest attack with a safe retreat, but the occasions are too rare to justify a slot."""),

c('Instant Pottery', '000001', 'DDD',
  """Over a minute, Cyrus shapes earth within 10 feet into simple clay objects of up to light Bulk that last an hour. At rank 2 they can be up to 1 Bulk and last 8 hours, and at rank 3 up to 2 Bulk and last a day.""",
  """Instant Pottery makes plain clay bowls, jars and similar objects with no moving parts, which a traveller rarely needs and can usually buy. It has no use in a fight, so it is not worth a slot or an item."""),

c('Invisible Item', '000002', 'CBC',
  """For an hour, an object Cyrus touches becomes invisible, so creatures cannot detect it unless they search and find it. The spell ends if the object is used in a hostile action; from rank 3 it lasts until his next daily preparations, and from rank 7 it is permanent.""",
  """Invisible Item hides an object from sight, which can get a weapon, a stolen document or a key past a casual search, or hide a valuable in a room. A search can still find it by touch, and it does not hide magical auras. Because the need is part of a plan, a scroll serves better than a slot, and a rank-3 scroll keeps the object hidden for a whole day."""),
]
