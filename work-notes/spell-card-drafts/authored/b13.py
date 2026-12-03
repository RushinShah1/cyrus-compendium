import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Invoke True Name', '003000', 'C--',
  """With one action Cyrus speaks the true name of a creature within 30 feet. Until the end of the turn it is off-guard against his spells and takes −2 to saves against them, and the first time one of his spells damages it that turn it has a weakness to that damage equal to twice the cantrip's rank.""",
  """Invoke True Name turns one turn into a decisive one against a single named enemy: its saves against his next spell are lower and the spell's damage is increased by a weakness. Through a Spellstrike, the save penalty applies to a save spell and the weakness to its damage. All of it depends on knowing the creature's true name, which happens only with a few important fiends, fey or villains, usually after research. It is worth a cantrip slot only for the fight in which that name is known."""),

c('Musical Accompaniment', '000002', 'C--',
  """For a minute, or 10 minutes from rank 2, orchestral music surrounds Cyrus and gives him +1 to Performance checks. At the GM's discretion the bonus also applies to Deception, Diplomacy and Intimidation, though some creatures are unmoved, and he takes −4 to Stealth while it plays.""",
  """Musical Accompaniment can give Cyrus a status bonus to Diplomacy for the length of a conversation, which adds to the item bonuses he already has. Whether it applies to Diplomacy at all is the GM's decision, and music that obviously plays to manipulate a listener may count against him with a suspicious noble. It is worth a cantrip slot on a day built around a negotiation if the GM allows the bonus.""",
  change='From level 3 it can give a 10-minute status bonus to Diplomacy, which adds to his item bonuses, if the GM allows it.'),

c('Protect Companion', '000100', 'D--',
  """For one action, Cyrus's eidolon or a minion he controls within 30 feet gains +1 to AC until his next turn. He can also use a reaction once to reduce damage to it by 10 at the cost of 5 of his own Hit Points, after which he must wait 10 minutes to cast it again; every second rank adds 10 to the reduction and 5 to the cost.""",
  """Protect Companion works on a familiar, which has the minion trait, so it becomes usable when the Witch Dedication gives Cyrus one at level 9. Even then it spends his action and reaction to protect a creature that should stay out of harm's way, and a reaction spent this way is one he cannot use for Reactive Strike. It is not worth a cantrip slot."""),

c('Root Reading', '000002', 'D--',
  """Cyrus senses through the roots of trees and bushes within 30 feet, learning of any unnoticed Medium or larger creatures there and gaining +1 to Seek them until the end of his next turn. He also learns whether such creatures passed through in the last hour, with a vague direction, and gains +1 to the first check to Track one.""",
  """Root Reading can reveal hidden creatures and recent passers-by in woodland, which helps against an ambush or when picking up a trail. It needs plants with roots, so it does nothing in a city or a dungeon, and the ally who scouts and tracks usually has better means of doing both. It is too narrow for one of his five cantrip slots."""),

c('Sigil', '000001', 'D--',
  """Cyrus places his personal mark, about an inch across, on a creature or object he touches; it can be visible or invisible, and he can switch it with a touch. It can be scrubbed off in 5 minutes, and on a creature it fades after a week, or longer at higher ranks.""",
  """Sigil marks property, a door or a person so that Cyrus can recognise it again. Chalk, paint or a note does the same in most cases, and the invisible mark is the only part that magic adds. It is not worth a cantrip slot."""),

c('Summon Instrument', '000001', 'D--',
  """Over three actions, Cyrus creates an ordinary handheld musical instrument that only he can play, which lasts an hour. From rank 5 it is a virtuoso instrument.""",
  """Summon Instrument provides an instrument for a performance, which matters only to a character who performs, and Cyrus does not. It is not worth a cantrip slot."""),

c('Take Root', '000100', 'D--',
  """With one action, roots grow from a willing creature within 30 feet for a round, giving it +1 to its Fortitude DC against Shove and its Reflex DC against Disarm and Trip. The bonus also applies to saves against effects that would remove a held item from its grasp.""",
  """Take Root protects against being shoved, tripped or disarmed for a single round, by a bonus of only 1. That might matter at the edge of a cliff or against an enemy known to disarm, but an action every round for such a small bonus is too much for someone who needs his actions for Spellstrike. It is not worth one of his five cantrip slots.""",
  change='An action each round for +1 against Shove, Trip and Disarm is too little for one of his five cantrips.'),

c('Tremor Signs', '000001', 'D--',
  """With one action, Cyrus sends a short pattern of tremors through the ground to a creature within 120 feet, even on another floor and without line of sight, and it can reply in the same way. The tremors carry only meanings agreed in advance; at rank 4 it reaches up to five creatures.""",
  """Tremor Signs is a silent, subtle signal that reaches an ally through walls and floors, which can coordinate an infiltration once signals have been agreed. It carries only those prearranged meanings, and creatures with tremorsense can feel it. Message carries actual words to anyone he can see and is the better cantrip for coordination."""),

c('500 Toads', '010002', 'CBD',
  """Hundreds of toads fill a 15-foot burst within 30 feet for a round, setting off any trap there that a Medium creature's weight or movement would trigger. Destroyed toads are replaced, and the area is difficult terrain while they last.""",
  """500 Toads is a cheap way to set off the traps in a corridor or room before anyone walks into it, which is exactly what a group needs in a trapped dungeon when no one has found the trigger. It does nothing for traps that need a hand to trigger, and in a fight its round of difficult terrain affects both sides. A low-rank scroll or two carried into a dungeon known for traps is the best way to use it."""),

c('Air Bubble', '000102', 'CDD',
  """A reaction when a creature within 60 feet enters an environment where it cannot breathe: a bubble of air forms around its head for a minute. The bubble ends as soon as the creature can breathe normally again.""",
  """Air Bubble saves a creature that is suddenly plunged underwater or into a cloud of airless or poisonous gas, without anyone losing a turn. Planned trips underwater are better served by Water Breathing, so its value lies in surprises, such as a collapsing bridge or a trap that floods a room. It takes his reaction and a rank-1 slot, and a scroll would need to be in his hand when the moment comes, which Aspera in both hands does not allow."""),
]
