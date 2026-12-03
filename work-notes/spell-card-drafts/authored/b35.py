import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Living Terrain', '333000', 'BDD',
  """Cyrus turns an unoccupied 10-foot burst of ground within 30 feet into churning earth for as long as he sustains the spell, up to a minute, and moves it up to 15 feet in a straight line when he casts it and the first time he sustains it each turn. Creatures it passes over take 4d6 bludgeoning damage with a Reflex save, are clumsy 1 until his next turn on a success, and are also knocked prone on a failure, or clumsy 2 on a critical failure; each rank adds 1d6.""",
  """Living Terrain rolls through a group of enemies and leaves each of them clumsy even on a successful save, which lowers their AC and Reflex, and knocks down those that fail. Prone enemies are off-guard to everyone, turn on Laughing Shadow's extra damage and provoke Reactive Strike when they Stand within his reach. The first pass comes with the casting, so two actions do useful work even if he never sustains it.

It cannot go into a Spellstrike, since it starts in an empty space, and sweeping it again each round costs the action he needs for recharging. It is a good control spell for the first round of a fight against a group on open ground.""",
  change='It makes enemies clumsy even on a successful save and knocks them prone on a failure, which is solid group control for two actions.'),

c('Magic Mailbox', '000003', 'CCC',
  """Over an hour, Cyrus links two closable containers until his next daily preparations. Whenever both stay closed for 10 minutes, their contents of up to 3 Bulk of non-living, non-magical material swap places, at any distance on the same plane.""",
  """Magic Mailbox lets the group exchange letters, reports and supplies with a patron, a contact or a base at any distance on the same plane, once each time the containers are opened and closed. For a negotiator managing relationships far from home it is a reliable channel that Sending cannot match for documents. It takes an hour to set up and lasts a day, so a wand is the natural way to keep it running."""),

c('Magnetize', '000300', 'CDD',
  """For a minute, a willing creature Cyrus touches draws metal attacks: ranged attacks with metal weapons or projectiles against creatures within 15 feet of it are redirected to it, and creatures within 15 feet that Strike anyone else with a metal melee weapon take −2 to the attack roll.""",
  """Magnetize protects the group by drawing metal attacks onto one well-armoured creature, which could be Cyrus himself, standing at the front in lattice armour, or an ally who is built to take hits. It does nothing against claws, spells or non-metal weapons, and it costs two actions in the fight. It is a defensive option for a fight against armed enemies with bows and blades, but a narrow one."""),

c('Mirage', '000003', 'CCC',
  """Over 10 minutes, Cyrus makes the natural terrain in a 50-foot burst within 500 feet look, sound, feel and smell like a different kind of terrain until his next daily preparations. It does not disguise structures or creatures until rank 5, when it can also disguise or create structures; anyone who touches or examines it can try to disbelieve it.""",
  """Mirage can hide a camp in a thicket that is not there, disguise a path or make a ford look like deep water. It lasts all day and covers a large area, which suits concealing the group's rest or misleading pursuers. Since it takes ten minutes, it belongs to planning, so a scroll or wand is the right way to carry it."""),

c('Misty Memory', '000003', 'CBD',
  """Over a minute, Cyrus raises a mist from a body of water of at least 5 square feet, which replays as silent silhouettes the events within 60 feet of the water at a time up to 24 hours earlier. Sustaining it, for up to 10 minutes, plays the scene backward or forward a minute at a time.""",
  """Misty Memory shows what happened at a scene during the last day, such as who came to a well, a fountain or a riverbank and what they did, which can reveal a crime or a meeting. It needs water at the scene and shows no faces or writing, so it often tells the group how many and what kind of people were there rather than who. It is an investigation tool for a scroll."""),

c('Ocular Overload', '002200', 'CCB',
  """Over 10 minutes, Cyrus prepares a ward lasting 24 hours that gives him a single reaction when a creature within 60 feet is about to make an attack roll against him. The creature attempts a Fortitude save and is dazzled until the end of the turn on a success, blinded until the end of the turn on a failure, and also dazzled for a minute on a critical failure.""",
  """Ocular Overload can blind an attacker just as it strikes at Cyrus, which makes the attack and the rest of that creature's turn much less likely to succeed, and even a success dazzles it. It works once a day and costs his reaction when it does, and it is best saved for the most dangerous enemy's first big attack. Since it is cast in the morning and lasts a day, a wand is the natural way to have it."""),

c('Pest Swarm', '303000', 'CDD',
  """Over three actions, Cyrus summons a Large swarm of pests within 30 feet until the end of his next turn, choosing cockroaches, mosquitoes, pigeons, rats, skunks or spiders. On arrival it deals about 4d6 damage to enemies in or around its space, and when it leaves at the end of his next turn it has a second effect, such as sickening, draining, tripping, a cone of acid or webs that slow.""",
  """Pest Swarm affects only enemies and gives two effects for one casting, damage when it arrives and a debuff when it leaves, such as sickened 2 from the cockroaches or prone from the rats. Its damage is modest for rank 4 and its area is small, and it takes a whole turn to cast, so it cannot go into a Spellstrike. For a magus who builds his turns around Spellstrike it is a poor trade."""),

c('Phantasmal Killer', '304000', 'ADD',
  """A creature within 120 feet sees the most fearsome thing it can imagine and attempts a Will save: 4d6 mental damage and frightened 1 on a success, 8d6 and frightened 2 on a failure. On a critical failure it must succeed at a Fortitude save or die, an incapacitation effect, and otherwise takes 12d6, flees and is frightened 4; each rank adds 2d6 on a failure and 3d6 on a critical failure.""",
  """Phantasmal Killer deals solid mental damage for its rank and leaves the target frightened even on a successful save, so the slot is never wasted on a living enemy that can feel fear. Through a Spellstrike it adds that damage to the Strike and makes the target easier for everyone to hit and to affect with further spells.

Its critical failure is where it differs from Vision of Death. The target must succeed at a Fortitude save or die, which can end a fight against an enemy well below his level, but that part has the incapacitation trait, and a target that survives takes 12d6 rather than the 16d6 Vision of Death would deal. It also lacks Vision of Death's clause that kills a target reduced to 0 Hit Points. That makes it the stronger choice against weaker enemies and the weaker one against a powerful foe.

Mindless creatures and anything immune to mental or fear effects ignore it.""",
  change='Graded on its merits, it matches Vision of Death except on a critical failure, and Vision of Death is graded A.'),

c('Ravenous Portal', '010002', 'CCD',
  """Over three actions, Cyrus wards a door within 30 feet for an hour. When a creature other than him and up to 10 chosen allies tries to open, unlock or break it, the door becomes an immobile mimic that attacks creatures in its reach for up to a minute and cannot be opened while it lasts.""",
  """Ravenous Portal turns a door behind the group into a guard that attacks anyone who follows, which can cover a retreat or protect a camp's entrance for an hour. The mimic cannot move, so enemies can choose another way in, and it is a planned defence rather than something for a fight in progress. A scroll covers it."""),

c('Reflective Scales', '100200', 'CDD',
  """For a minute, Cyrus gains resistance 5 to acid, cold, fire, electricity or poison, chosen when he casts it. With a two-action activity he can explode the scales, dealing 1d6 damage of that type for every 10 damage they prevented, up to 10d6, to all creatures within 20 feet with a basic Reflex save, which ends the spell; every second rank adds 5 resistance and 5d6 to the maximum.""",
  """Reflective Scales gives a modest resistance to one element for a minute, which Resist Energy gives for longer from a lower rank. The explosion only becomes worthwhile after he has absorbed a great deal of damage, costs two actions, and hits his allies within 20 feet. It is a narrow use of a rank-4 slot."""),
]
