import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Explosive Dust', '100000', 'DDD',
  """For a minute, hard-to-see explosive dust fills a 5-foot burst within 10 feet of Cyrus. He and his allies pass through safely, but an enemy moving into the dust takes 1d4 fire damage for each square it crosses, after which those squares are safe; every second rank adds 1d4.""",
  """Explosive Dust deals a few points of fire damage to an enemy that walks through four squares beside Cyrus, and each square works only once. Aspera's reach and Reactive Strike already punish enemies who approach him far more, so the dust adds almost nothing for two actions and a slot.""",
  change='1d4 fire damage per square, once per square, adds almost nothing to the threat his reach already poses.'),

c('Extract Poison', '100002', 'CCD',
  """Cyrus touches an object and attempts to counteract one poison he knows is on or in it, such as a poisoned drink or blade. If he succeeds, the object is no longer poisonous and the poison coats a weapon he holds, adding 1d6 poison damage per level of the poison to his next successful attack before the end of his next turn.""",
  """Extract Poison's real use is neutralising a poison that has been found, such as a poisoned goblet at a banquet, an assassin's coated blade or a trapped needle, which suits the courts and intrigues where Cyrus does his negotiating. The coating on Aspera afterwards is a small bonus to his next hit. It needs the poison to be detected first and a successful counteract check, so a scroll carried into dangerous company is the best way to have it.""",
  change='Its main use is neutralising a poison in food, drink or on a blade, which matters in the courts where he negotiates.'),

c('Falsify Heat', '000001', 'DCD',
  """For 8 hours, a willing creature or object within 60 feet appears to have a body temperature Cyrus chooses, to every sense. Matching the surroundings makes it invisible to heat-sensing abilities and gives +2 to Impersonate an undead, a cold-blooded creature or an object, while a warm setting gives +2 to Impersonate a warm-blooded creature; at rank 4 it affects 10 creatures.""",
  """Falsify Heat helps a disguise or a hiding place hold up against creatures that sense heat, and it can let a living infiltrator pass for an undead servant among undead. Those situations are narrow and come as part of a plan, so a scroll is the most it deserves."""),

c("Familiar's Resurrection", '000001', 'DCD',
  """Over 10 minutes, Cyrus brings his dead familiar of level 4 or lower back to life with 1 Hit Point. Each rank raises the maximum level by 2.""",
  """Familiar's Resurrection matters to Cyrus from level 9, when the Witch Dedication gives him a familiar that also supplies his witch cantrip. Bringing it back at once avoids the downtime normally needed to replace it, but it needs a slot high enough for the familiar's level, which at level 9 means rank 5. A scroll kept for the occasion is better than a prepared slot."""),

c('Far-Flung Fetch', '000002', 'CCD',
  """With one action, Cyrus teleports an unattended object of light Bulk or less within 60 feet into his free hand, or to his feet if he has no hand free. Higher ranks extend the range and the size of the object, and at rank 7 it can reach anywhere on the planet; it has the subtle trait.""",
  """Far-Flung Fetch lets Cyrus take a key from a table across the room, lift a document from a desk under a guard's nose or grab an item from a trap's reach, quietly and in a single action. It cannot take anything held by a creature, and Telekinetic Hand moves small objects at no cost when speed and secrecy do not matter. It is worth a scroll for a planned theft."""),

c('Fear the Sun', '003000', 'CDD',
  """A creature within 30 feet attempts a Fortitude save and is then immune for a minute. On a success it is dazzled for a round, on a failure for a minute, and on a critical failure it gains light blindness for a minute and is blinded at once if it is in bright light; at rank 6 it affects 10 creatures.""",
  """Fear the Sun dazzles its target even on a successful save and for a whole minute on a failure, which gives each of its attacks a one-in-five chance to miss, and it can go into a Spellstrike as a Fortitude payload. Dazzled is a modest penalty for a rank-2 slot, and the strong result needs a critical failure. Heightened to rank 6 it reaches ten enemies, which makes it a more interesting group debuff from a high slot."""),

c('Feast of Ashes', '002000', 'DDD',
  """Over three actions, a living creature within 30 feet attempts a Fortitude save against a curse of endless hunger lasting a week. A success leaves it fatigued for a round, and a failure leaves it fatigued and taking 1d4 damage a day that cannot be healed while the curse lasts; each rank adds 1d4.""",
  """Feast of Ashes is a slow curse for a prisoner or a long-standing enemy rather than a fight, since it takes a whole turn and does little in the moment beyond fatigue. A week of fatigue lowers an enemy's AC and saves by 1, which could matter against someone the group will meet again, but that is a narrow use for a whole turn and a slot.""",
  change='A whole turn for a week-long curse that does little during the fight is not worth a slot.'),

c('Final Sacrifice', '500000', 'DDD',
  """Cyrus makes a minion he summoned or permanently controls within 120 feet explode, killing it and dealing 6d6 fire damage to creatures within 20 feet of it with a basic Reflex save. A minion with the cold or water trait deals cold damage instead; each rank adds 2d6.""",
  """Final Sacrifice needs a minion, and the only one Cyrus will have is the familiar from his Witch Dedication, which also supplies his witch cantrip. Blowing it up costs him that familiar until it can be replaced, which is far too high a price for one burst of fire."""),

c('Fireproof', '000001', 'DDD',
  """Over a minute, Cyrus makes an object of up to 10 Bulk unable to conduct heat or catch fire for an hour, giving it fire resistance 10, and fire effects targeting it must first succeed at a counteract check against his spell DC. It lasts a day at rank 4 and permanently at rank 6.""",
  """Fireproof protects a scroll case, a rope bridge or a cart from fire, which can matter when the group expects fire magic or a burning building. It protects objects rather than people and the need is rare, so it is not worth a slot or an item."""),

c('Flame Wisp', '100000', 'CDD',
  """For a minute, three wisps of fire float around Cyrus, and after he damages a creature with a Strike, one wisp flies at it for 1d4 fire damage and is used up. Casting a fire spell while he has fewer than three creates a new wisp; every second rank adds 1d4.""",
  """Flame Wisp adds a little fire damage to Cyrus's next three hits, and a Spellstrike with a fire spell such as Ignition replaces each wisp as it is used, so the bonus can last the whole minute. Even so, 1d4 on each hit is very little for two actions and a rank-2 slot, and a property rune on Aspera does more without either. It is a weak use of a slot."""),
]
