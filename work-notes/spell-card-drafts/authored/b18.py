import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Stick On', '020000', 'DDD',
  """Cyrus's free hand oozes an adhesive that sticks him to a creature or object he touches for a minute, until it Escapes or he dismisses the spell. A smaller creature is immobilized and dragged along with him, a creature of his size drags and is dragged with all movement as difficult terrain, and a larger creature drags him.""",
  """Stick On needs a free hand, which means letting go of Aspera and leaving him unable to Strike with it while the spell lasts. Gluing himself to a creature also hampers his own movement as much as it hampers the target's, which undoes the mobility Laughing Shadow gives him. It works against everything his fighting relies on."""),

c('Summon Construct', '100100', 'DDD',
  """Over three actions, Cyrus summons a construct of level −1, rising to higher levels at higher ranks, which fights for him for as long as he sustains the spell, up to a minute.""",
  """Summon Construct takes a whole turn to cast and an action every round to keep the construct acting, which is the action Cyrus needs for recharging his Spellstrike. The construct it brings is well below the level of the enemies he faces at every rank, so it rarely does enough to repay that cost."""),

c('Summon Undead', '100100', 'DDD',
  """Over three actions, Cyrus summons an undead creature of level −1, rising to higher levels at higher ranks, which fights for him for as long as he sustains the spell, up to a minute.""",
  """Summon Undead has the same problem as every summoning spell for Cyrus: a whole turn to cast and an action each round to direct the minion, which he needs for recharging his Spellstrike. The creature is well below the level of his enemies at every rank, so it adds little to a fight."""),

c('Synchronize', '000001', 'DDD',
  """Cyrus places a small sigil on up to five willing creatures he touches, which flashes three times at a moment he chooses, up to 24 hours later, precise to the second. At rank 2 it can mark up to 20 creatures.""",
  """Synchronize gives a group a silent, exact signal to act at the same moment, such as for a coordinated raid from several directions. That kind of plan is rare, and Message or an agreed time on a good clock serves most groups well enough, so it is not worth a slot."""),

c('Synchronize Steps', '000020', 'CDD',
  """For as long as Cyrus sustains it, up to a minute, two willing creatures within 30 feet are linked so that when one Steps or Strides, the other can use a reaction to do the same. At rank 5 it links up to 10 creatures within 60 feet.""",
  """Synchronize Steps lets Cyrus and a melee ally move together, so a Stride of his can bring the ally along to keep a flank, or the ally's movement can carry him into position. It uses both creatures' reactions, which Cyrus wants for Reactive Strike, and an action each round to keep it. The positioning it gives is rarely worth that cost."""),

c('Temporary Tool', '000001', 'DDD',
  """Over a minute, Cyrus conjures a simple tool, such as a shovel or a rope, which lasts for one activity or one minute and then vanishes.""",
  """Temporary Tool produces something the group could have carried, and only for a single use. A well-packed kit covers the same need, so it is not worth a slot or an item."""),

c('Thicket of Knives', '001000', 'DDD',
  """For a minute, phantom copies of Cyrus's weapon arm give him +2 to Deception checks, and let him Feint and add his level to the check even if he is untrained in Deception.""",
  """Thicket of Knives makes Feint usable for Cyrus, which can leave an enemy off-guard to his next melee attack and turn on Laughing Shadow's extra damage. A Feint costs the action he would otherwise use to recharge his Spellstrike each turn, and Improvise Strategy gives him off-guard without a Deception check from level 7, so the spell adds little to his turns."""),

c('True Strike', '000600', 'SCC',
  """With one action, the next attack roll Cyrus makes before the end of his turn is rolled twice, using the better result. That attack also ignores circumstance penalties to the roll and the flat check for a concealed or hidden target.""",
  """True Strike is an excellent spell that does what Sure Strike does (see Sure Strike), whether it is used exactly as written or with the errata's 10-minute immunity.""",
  change='It does what Sure Strike does, with or without the 10-minute immunity, so it takes Sure Strike\'s grades.'),

c('Weaken Earth', '003001', 'CCD',
  """For a minute, a creature, object, hazard or structure of stone or earth that Cyrus touches loses 5 Hardness, affecting up to a 5-foot cube of an object, or gains weakness 3 to physical damage if it has no Hardness. A target with a Fortitude save negates it with a success; every second rank adds 5 to the reduction, 3 to the weakness and another cube.""",
  """Weaken Earth has two uses. Against a creature of earth or stone, such as an earth elemental, it adds 3 to every physical hit the group lands for a minute, and it can go into a Spellstrike as a Fortitude payload. Against a stone wall, a door or a barricade, it lowers the Hardness enough for Aspera to break through quickly. Both uses depend on the material, so it is a spell for a known enemy or obstacle rather than for daily preparation.""",
  change='It gives earth and stone creatures a weakness to physical damage and softens stone for breaking through, which is more than a mundane job.'),

c('Weave Wood', '000001', 'DDD',
  """Over a minute, Cyrus turns up to 1 Bulk of raw wood, reeds or plant fibre into as many as four woven objects, such as a basket, a hat, a mat or a wicker shield, with Hardness 2 and 8 Hit Points. Each rank adds 1 Bulk and two objects.""",
  """Weave Wood makes simple woven goods from plant material, which a traveller rarely needs and can usually buy or make by hand. It has no use in a fight, so it is not worth a slot or an item."""),
]
