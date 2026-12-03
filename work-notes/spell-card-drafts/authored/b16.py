import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Item Facade', '000002', 'CCC',
  """For an hour, an object up to 10 feet on each side that Cyrus touches looks and feels either brand new or broken and shoddy, and a broken object can be made to look intact. A creature that handles it can try to disbelieve the illusion; the spell lasts a day at rank 2 and permanently at rank 3.""",
  """Item Facade can make a valuable object look worthless, so that Aspera or a stolen relic draws no interest from a thief or a guard, or make a damaged object look sound for a deception. Anyone who handles the object can see through it, and it does not hide magical auras. It is a small aid to an infiltration that a scroll covers when the plan needs it."""),

c('Lock', '000002', 'CCC',
  """A lock, door or container with a latch that Cyrus touches is magically locked until his next daily preparations, with an Athletics and Thievery DC equal to his spell DC or the lock's DC plus 4, whichever is higher. He can open it with a touch, and at rank 2, for 6 gp of precious metal, it lasts indefinitely.""",
  """Lock secures a door behind the group, which can slow pursuers or keep a camp's room safe overnight, and its DC rises with his spell DC, so it stays hard to force. A barred door or a wedge does much the same where one is available, and the need is rarely urgent, so a scroll or wand is enough."""),

c('Message Rune', '000001', 'CCD',
  """Over 5 minutes, Cyrus records a message of up to 5 minutes and inscribes a visible rune on a surface or small object, along with a condition. For a day, any creature that meets the condition can touch the rune to hear the message telepathically, and he knows when it is heard; every second rank extends the duration.""",
  """Message Rune leaves a long, private message for an ally or a contact that only the intended listener can hear, which suits a group that splits up or works through intermediaries. The rune itself is visible, so it marks the spot for anyone watching, and Embed Message covers most of the same needs. A scroll is enough for the occasions it is wanted."""),

c('Metal Merged', '000100', 'DDD',
  """With one action, Cyrus welds himself to a metal weapon he is wielding for a minute, so he cannot drop it and gains +4 to his Reflex DC against Disarm.""",
  """Metal Merged protects Aspera from being disarmed or dropped, which would matter against an enemy known to disarm. That is too narrow a threat to prepare for, and his relic is unlikely to leave his hands otherwise, so it is not worth a slot."""),

c("Necromancer's Generosity", '000100', 'DDD',
  """An undead minion Cyrus controls within 30 feet regains 1d8+4 Hit Points and gains +2 to saves against vitality effects for a minute. Each rank adds 1d8+4 to the healing.""",
  """Necromancer's Generosity heals only an undead minion, and Cyrus does not control any undead. It has no use for him."""),

c('Negate Aroma', '000002', 'CCD',
  """For an hour, a willing creature Cyrus touches has no scent, so creatures that sense by smell do not notice it passively. A creature Seeking with scent and other senses might notice the missing smell; at rank 5 it reaches 10 creatures within 30 feet.""",
  """Negate Aroma lets Cyrus or an ally slip past guard dogs, wolves and other creatures that rely on scent, which matters in some infiltrations and in escaping a pursuit by trackers. At rank 1 it covers only one creature, and the need is narrow and planned in advance, so a scroll is the most it deserves."""),

c('Nudge the Odds', '000001', 'DDD',
  """For an hour, Cyrus gains +1 to Games Lore checks to gamble and treats a critical failure on them as a failure, while one of his facial features turns a distinctive gold. Gamblers regard it as cheating, and at rank 5 the bonus is +2 and lasts until his next preparations.""",
  """Nudge the Odds helps only at a gambling table, and it marks Cyrus visibly as someone using magic to cheat. Winning a game might occasionally open a social door, but the risk of being caught outweighs a small bonus to a skill he does not have, so it is not worth a slot."""),

c('Overselling Flourish', '002000', 'CDD',
  """A reaction when a creature within 60 feet damages Cyrus: he makes a theatrical show of being hurt, and the creature attempts a Will save. On a success it is dazzled until the start of his turn, on a failure also off-guard, and on a critical failure it spends its remaining actions watching him.""",
  """Overselling Flourish punishes an enemy that has just hit Cyrus, making the rest of its attacks that turn less likely to land and, on a failure, leaving it off-guard to allies who act before him. Both effects end when his turn begins, so they do nothing for his own Spellstrike. It uses the reaction he keeps for Reactive Strike, and a scroll would have to be in his hand, which Aspera does not allow. It is a minor option for a spare low slot."""),

c('Pet Cache', '000001', 'DDC',
  """With one action, Cyrus draws his companion into a pocket dimension for up to 8 hours, where it has air, food and water. He can dismiss the spell to release it, and it also ends if he dies or enters an extradimensional space.""",
  """Pet Cache keeps the familiar that the Witch Dedication gives Cyrus at level 9 safe from area spells and from enemies who target it, and lets him take it into places where an animal would be unwelcome. A familiar can usually be kept out of harm's way without it, so it is worth having only as a wand used on dangerous days."""),

c('Pyroclastic Truth', '600000', 'DDD',
  """An impossible spell that takes three actions and costs a flask of lava from an active volcano: a blast of liquid fire deals 2d12 fire damage to every creature, structure and object in a 100-foot burst within 500 feet. Creatures damaged are marked for a minute, and fuelling the spell deals persistent fire damage to them, while the caster bears a mark that frightens him whenever he takes fire damage and destroys his soul if fire kills him.""",
  """Pyroclastic Truth is an impossible spell, which a creature can cast only once in its life, with a rare and costly component and a lasting curse on its caster. Its blast covers an area so large that it would burn his allies and any buildings along with his enemies, and the curse is dangerous for someone who fights at the front. It has no sensible place in his spellbook."""),
]
