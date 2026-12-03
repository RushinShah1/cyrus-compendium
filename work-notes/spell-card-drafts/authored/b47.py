import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

R10 = 'A magus cannot prepare rank-10 spells, but he can cast them from rank-10 scrolls; there are no rank-10 wands.'

CARDS = [
c('Remake', '000004', 'FCF',
  """Over an hour, using a remnant of the item, Cyrus re-creates a destroyed object that fits in a 5-foot cube and that he can picture clearly, in perfect condition, restoring its constant magical properties. It cannot remake artifacts or items above level 20.""",
  """A magus never gains rank-10 slots, so Cyrus can only cast Remake from a scroll. It can restore a destroyed heirloom, key or piece of evidence from a fragment, which may matter to a story, and a scroll bought for that purpose is the only way he would use it. Whether it could restore a relic such as Aspera is for the GM. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""",
  change=R10),

c('Shadow Army', '235000', 'FBF',
  """Over three actions, dozens of shadow copies of Cyrus swarm a 50-foot burst within 500 feet for a minute, letting him Hide and Sneak among them. Each enemy in the area when it is cast, or ending its turn there, takes 3d10 mental and 3d10 bludgeoning damage with a Will save, and on a failure suffers a condition he chose when casting, clumsy 2, enfeebled 2, off-guard or slowed 1, until the end of its next turn.""",
  """A magus never gains rank-10 slots, so Cyrus can only cast Shadow Army from a scroll. It affects only enemies, lasts a minute and punishes every enemy that stays in a huge area each turn; choosing off-guard turns on Laughing Shadow's extra damage against every enemy that fails, and slowed takes an action from each. It is one of the few rank-10 spells that suits his fighting, and worth a scroll for a final battle. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""",
  change=R10),

c('Summon Oliphaunt of Jandelay', '530020', 'FDF',
  """A mythic spell that costs a Mythic Point: over three actions, Cyrus summons the Oliphaunt of Jandelay within 500 feet until the end of his next turn. It arrives in a 60-foot burst dealing force damage and hurling creatures away, and departs in a 200-foot trample that crushes everything in its path and destroys force effects.""",
  """Summon Oliphaunt of Jandelay requires a Mythic Point, which only a mythic character has, and Cyrus is not one; a magus also never gains rank-10 slots. It has no place in his plans. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""",
  change=R10),

c('Veil of Broken Reality', '055003', 'FDF',
  """An impossible spell that a creature can cast only once in its life, costing a mile of dream spider silk infused with the Maelstrom: for a day, every creature that enters or starts its turn in a 100-mile burst attempts a Will save against being slowed and losing reactions, and afterwards all events in the area are erased from every memory and record. Its caster is left with a mark that makes everyone forget him.""",
  """Veil of Broken Reality is an impossible spell, usable once in a lifetime, with a cost beyond reach and a lasting curse that would erase Cyrus from the memories of everyone he knows. A magus also never gains rank-10 slots. It has no sensible place in his plans. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""",
  change=R10),

c('Wish', '000005', 'FCF',
  """Cyrus states a wish that duplicates any arcane spell of rank 9 or lower he has access to, a spell of rank 7 or lower from another list, an effect of similar power, or reverses effects that refer to wish. The GM may allow greater effects at some risk.""",
  """A magus never gains rank-10 slots, so Cyrus can only cast Wish from a scroll. Like Manifestation, which replaced it in the remaster, a scroll of it is a reserve answer to whatever problem arises, at about 8,000 gp, though a scroll of the particular spell needed costs far less when the need can be foreseen. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""",
  change=R10),
]
