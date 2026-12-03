import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Floating Harness', '000001', 'DDD',
  """For an hour, Cyrus's companion, eidolon or familiar is held in a magical harness that keeps it adjacent to him whatever way he moves, even flying, climbing or swimming. It cannot move away from him, and forced movement that separates them ends the spell; at rank 4 it lasts 8 hours.""",
  """Floating Harness keeps the familiar that Cyrus gains at level 9 with him when he flies or climbs. A familiar can usually ride on his shoulder or in a pack for the same effect, so it is not worth a slot or an item."""),

c('Frozen Lungs', '201000', 'CDD',
  """Freezing water fills a living creature's lungs within 30 feet, dealing 2d8 cold damage with a Fortitude save. For a minute afterwards, it takes 1 cold damage on a success, 1d8 on a failure or 2d8 on a critical failure each time it Casts a Spell or uses an auditory action; every second rank adds 2d8 to the initial damage and 1d8 to the later damage.""",
  """Frozen Lungs can go into a Spellstrike as a Fortitude payload, and against a spellcaster it keeps hurting every time the enemy casts for a minute, which punishes the creatures most likely to fail a Fortitude save. Its first hit is below the usual damage for its rank, and against an enemy that does not cast or speak it adds nothing after that. It does nothing to undead or constructs. It is worth a slot for a fight against a living enemy caster."""),

c('Ghostly Carrier', '000101', 'DDD',
  """For a minute, a Tiny semi-corporeal figure hovers near Cyrus, and when he casts a spell with a range of touch, it can carry the spell to a creature within 120 feet and return. It uses his attack bonuses and has his AC and saves, but any damage destroys it.""",
  """Ghostly Carrier lets Cyrus deliver touch spells at long range, but Spellstrike already carries his touch spells to the end of Aspera's reach with the Strike's attack roll. Using the carrier would mean giving up Spellstrike for his spell attack modifier, against a distant target, after spending two actions and a slot. It works against his plan rather than with it."""),

c('Glacial Causeway', '010030', 'CDD',
  """For a minute, a path of ice extends up to 120 feet in a straight line from Cyrus. Whenever he ends his turn on it, he is quickened until the end of his next turn and can use the extra action only to Stride, while other creatures treat the path as difficult terrain.""",
  """Glacial Causeway gives Cyrus a free Stride every turn while he stays on the path, which is valuable to a magus whose turns are short of actions, and it slows enemies who try to cross or follow it. It only helps in a fight that runs along a straight line, such as a corridor, a bridge or a road, and it slows his allies as much as his enemies. Haste gives a more flexible extra action from rank 3, so this is a narrow choice."""),

c('Helpful Reload', '000100', 'DDD',
  """A reaction when an ally within 30 feet makes a ranged Strike with a weapon of reload 1 or less: Cyrus reloads it from the ally's ammunition. Higher ranks add a +1 bonus to the ally's next Strike, let the ally choose the ammunition and at rank 8 summon magical ammunition.""",
  """Helpful Reload saves an ally with a crossbow or firearm an action each round, but it costs Cyrus his reaction, which he needs for Reactive Strike, and a slot. It is only worth considering alongside an ally who depends on a reloading weapon."""),

c('Helpful Scribe', '000001', 'DDD',
  """For as long as Cyrus sustains it, up to 10 minutes, a floating quill copies text from a non-magical book onto blank pages at about a page a minute. It cannot translate, decode or copy magical writing.""",
  """Helpful Scribe saves time copying a document, which can matter when a book has to be returned or cannot be taken. It requires an action every round to keep it going and copies only ten pages, so a few minutes of copying by hand does nearly as much. It is not worth a slot."""),

c('Helpful Wood Spirits', '012001', 'CDD',
  """For as long as Cyrus sustains it, up to a minute, small wood spirits occupy a 5-foot burst within 30 feet and do one task each round. They can do chores, distract enemies so that creatures in the area are off-guard unless they succeed at a Reflex save, make the area difficult terrain, or Seek using his Perception; each time he sustains the spell he can move them 10 feet and change the task.""",
  """Helpful Wood Spirits can make enemies off-guard without anyone flanking them, which turns on Laughing Shadow's extra damage and helps his allies' attacks too. The spirits cannot be attacked or dispersed. Their area is small and a successful Reflex save avoids the effect, and keeping them working costs the action he needs for recharging his Spellstrike. Off-guard is usually easy for him to get through flanking or, from level 7, Improvise Strategy, so this is a narrow option.""",
  change='The spirits can make enemies off-guard on a failed save, which is more than the mundane job the old reason described.'),

c('Illusory Shroud', '000002', 'CCD',
  """For a minute, a willing creature Cyrus touches gains +1 to Stealth checks to Hide and Sneak. It can become hidden without cover or concealment, and is not automatically observed when it ends a Sneak in the open.""",
  """Illusory Shroud lets a scout hide in plain sight for a minute, which can get an ally across an open room unseen. A minute is short for an infiltration, and Invisibility does the job more reliably from the same rank, so it is a minor option that a scroll covers."""),

c('Infernal Supervision', '000002', 'DCD',
  """For 10 minutes, Cyrus gains the Additional Lore feat for Legal Lore and +1 to Deception and Intimidation checks, or +2 against holy creatures. The spell has the unholy trait and lasts an hour at rank 4 and 8 hours at rank 6.""",
  """Infernal Supervision gives Cyrus temporary training in Legal Lore, which could help him through a contract, a trial or a dispute over a law in a court where he is negotiating. Its other bonuses go to skills he does not rely on, and its unholy trait may matter to allies or institutions that oppose it. A scroll for a legal confrontation is the most it deserves."""),

c('Instant Armor', '000203', 'CCB',
  """Over 10 minutes, Cyrus sends the armour he is wearing into an extradimensional space for up to 24 hours, keeping it invested but granting none of its benefits. He gains the Armor Up! action, which returns the armour to his body with a snap of his fingers.""",
  """Instant Armor lets Cyrus attend a court, sleep or travel unarmoured and be in his lattice armour within a single action when trouble starts, rather than spending minutes putting it on. For someone who spends much of his time negotiating in places where armour would cause offence, that protection against an ambush is worth having. Since it lasts a day and is cast in the morning or before an audience, a wand is the natural way to carry it."""),
]
