import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Glowing Trail', '000001', 'DDD',
  """For an hour Cyrus leaves a faint trail of mist wherever he moves, visible in a colour he chooses or invisible to everyone but him. Each part of the trail fades after 10 minutes, or after a day, a week, a month or a year at ranks 3, 5, 7 and 9.""",
  """Glowing Trail marks the way he has come, so he can find his way back through a maze, a cave system or a fog, or leave a path for allies to follow. The invisible version can be seen only by him, which keeps enemies from following it. Chalk marks and a rope do the same job in most places, and the spell has no use in a fight, so it is not worth a slot or an item."""),

c('Gritty Wheeze', '302000', 'CDD',
  """A 15-foot cone of grit and sand that deals 2d4 bludgeoning damage on a Fortitude save, with half on a success and none on a critical success. A failure also leaves a creature dazzled for a round, and a critical failure for a minute; water and plant creatures fare one step worse, and each rank adds 2d4.""",
  """Gritty Wheeze is a cone, so it works with Expansive Spellstrike and can be aimed away from his allies from beside the target. Its damage is low for an area spell and grows by only 2d4 a rank, and the dazzled condition on a failure lasts only a round, which gives each enemy a small chance to miss with one turn's attacks. It targets Fortitude where most cones target Reflex, which is its one distinction. It is a weak choice for a rank-1 slot, which Sure Strike usually takes."""),

c('Personal Rain Cloud', '100200', 'CDD',
  """A rain cloud follows one creature within 60 feet for a minute, giving it fire resistance 2, putting out ordinary flames and damaging a creature with weakness to water by the amount of its weakness at the end of each of its turns. An unwilling creature can avoid the cloud with a Reflex save, and each rank adds 2 to the resistance.""",
  """Personal Rain Cloud has two uses. Cast on Cyrus or an ally, it gives a small resistance to fire for a minute, which at rank 1 is too little to matter but reaches 10 from a rank-5 slot. Cast on an enemy with a weakness to water, it deals that weakness every turn for a minute unless the enemy succeeds at its save, which is rarely much damage. Neither use is common enough to justify a slot, and Resist Energy gives more resistance, to any one element, for ten times as long."""),

c('Reed Whistle', '000100', 'DDD',
  """For an hour, Cyrus can whistle through an enchanted blade of grass as a reaction to Point Out a creature he can detect, which uses up the spell's remaining duration. He and his allies then gain +2 to Perception checks to Seek that creature for 1d4 rounds; at rank 3 the duration becomes 4 hours, allowing up to four uses.""",
  """Reed Whistle turns Point Out into a reaction and adds a bonus to finding the creature, which helps his allies against an invisible or hidden enemy that he has located. It costs his reaction, which he would sooner keep for Reactive Strike, and it only matters when he can sense an enemy that his allies cannot. That situation is too rare to prepare for, so it is not worth a slot or an item."""),

c('Scorching Blast', '500000', 'CDD',
  """For one action Cyrus gathers fire around his fist, and for the rest of his turn he can spend single actions to make ranged spell attacks within 30 feet for 2d8 fire damage each. A critical hit adds 1d6 persistent fire damage; each rank adds 1d8, and 2 to the persistent damage.""",
  """Scorching Blast gives Cyrus a fire attack at 30 feet for each action he has left after casting it, so one turn can hold two blasts. The spell itself has no attack roll, so it cannot go into a Spellstrike, and each blast uses his spell attack modifier rather than Aspera's, with the multiple attack penalty applying to the second. Its damage is good at rank 1 but grows by only 1d8 a rank.

That makes it a way to fight an enemy he cannot reach for a whole turn, with fire for an enemy weak to it. Laughing Shadow's mobility and Dimensional Assault usually get him into reach instead, so it earns a low slot only when the enemies are expected to stay out of reach."""),

c('Scouring Sand', '003001', 'CDD',
  """Grit fills a 10-foot burst within 60 feet for as long as Cyrus sustains it, up to a minute, loosening plant-based difficult terrain and attempting to counteract effects that create such terrain. Each creature in the area when he casts it, or that ends its turn there, attempts a Reflex save and is dazzled for a minute on a failure until it spends an Interact action to clear its eyes; a critical failure also blinds it for its next action.""",
  """Scouring Sand can be delivered through Expansive Spellstrike, centring the burst on a corner of the target's square, and every creature in it that fails its save is dazzled until it spends an action clearing its eyes. Dazzled gives each attack a one-in-five chance to miss, so against a group it either costs several enemies an action or makes their attacks less reliable for the rest of the fight. The burst is wide enough to catch allies fighting beside the target, and keeping the area in place costs an action each round that he needs for recharging.

Its other use is clearing tangled undergrowth and plant-based spells such as entangle, which matters in forest fighting. It is a modest effect for a rank-1 slot, which Sure Strike usually takes."""),

c('Threefold Limb', '322030', 'BDD',
  """Cyrus turns a limb into ice, water or steam and makes a melee spell attack against one creature for 2d6 damage, doubled on a critical hit. Ice deals cold damage and reduces the target's Speeds by 10 feet until his next turn, water deals bludgeoning damage and lets him Reposition the target up to 10 feet, and steam deals fire damage and makes everyone concealed to the target until his next turn or until it clears the steam; each rank adds 2d6.""",
  """Threefold Limb is an attack spell, so a Spellstrike carries it to the end of Aspera's reach and uses the Strike's roll, and its damage keeps pace with the better attack spells at every rank. Each hit adds a choice of three effects. The water form moves the target up to 10 feet, which can pull an enemy off an ally, into a flank for him, or away from an ally it threatens. The ice form stops an enemy that tries to escape his reach, and the steam form makes the target's attacks less reliable for a round.

None of these effects is as strong as Briny Bolt's blindness, but being able to choose between them, and between three damage types, makes it a flexible attack spell for a low slot. The Reposition needs no check once the spell hits, and as with the Reposition action the target stays within his reach and can't be moved through obstacles.""",
  change='It is a touch attack spell that works through Spellstrike and adds a choice of forced movement, a Speed penalty or concealment on each hit.'),

c('Unbroken Panoply', '000001', 'DDD',
  """For an hour, Cyrus touches a broken weapon and suppresses its broken condition, while the weapon gains the nonlethal trait. Its wielder can add the weapon's item bonus to attack rolls to Diplomacy checks, and the spell ends if the weapon is damaged or broken again.""",
  """Unbroken Panoply can make a broken weapon usable for an hour, which matters only if an ally's weapon is broken in a fight with no time to repair it, and then the weapon only deals nonlethal damage. Its other effect would let Cyrus add a broken weapon's potency bonus to Diplomacy while holding it, but his worn items already give an item bonus to Diplomacy, and only the higher one applies. It is a spell built for an adventure's ceremonies rather than for his needs."""),

c('Allfood', '000001', 'DDD',
  """Over a minute, Cyrus turns an unattended non-magical object of 1 Bulk or less into bland, edible food that feeds a Medium creature for a day. If no one eats it within a day it reverts; each rank doubles the Bulk he can transform.""",
  """Allfood solves hunger when the group has run out of food and has something to spare, such as wood or cloth. Rations, Survival and Create Food cover that need, and it never matters in a fight, so it is not worth a slot or an item."""),

c("Bee-Man's Summons", '000002', 'CCC',
  """Until his next daily preparations, Cyrus senses whenever someone speaks his full name within 500 feet, with a vague sense of who they are. As a reaction he can ask them telepathically whether they mean to summon him, and if they say yes he knows their direction and distance for up to 10 minutes; higher ranks widen the area and at rank 7 let him talk to the speaker instead.""",
  """Bee-Man's Summons works best as an agreed signal: if the group splits up, an ally in trouble only has to say Cyrus's full name and he learns where they are. It also tells him when someone nearby is discussing him, which can be useful in a city where he is negotiating. It needs no actions once cast and lasts all day, but it costs a rank-2 slot for something that may never happen, so a scroll or a wand used on mornings when the group expects to separate is the better way to carry it."""),
]
