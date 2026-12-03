import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Mimic Spell', '000002', 'CDD',
  """A reaction when a creature within 120 feet casts a spell of Cyrus's tradition and of a rank no higher than this spell's. He attempts to counteract it, and if he would succeed, the spell is not stopped; instead he can cast it himself on his next turn, heightened to this spell's rank, without using a slot, and can hold it for up to a minute by sustaining.""",
  """Mimic Spell turns a rank-8 slot into whatever arcane spell an enemy or ally happens to cast nearby, heightened to rank 8. It does not stop the enemy's spell, the copy costs the same actions as the original on his next turn, and it uses his reaction, which he would sooner keep for Reactive Strike. Whether it produces anything worth having depends entirely on what the other side casts, which is too uncertain for a rank-8 slot."""),

c('Prying Survey', '000004', 'CBC',
  """Over a minute, Cyrus creates eight invisible floating eyes that search everything within 120 feet of him for an hour. With an action he can send one to a spot and Seek from there, and while exploring at half speed he gains the benefits of both Scout and Search, however fast the area is covered; at rank 10 the area becomes a 500-foot emanation.""",
  """Prying Survey is a thorough scouting and searching tool for an hour of exploration, finding hidden doors, traps and lurking enemies across a large area while the group moves through a dungeon or a building. It uses Cyrus's own Perception. It costs a rank-8 slot for what is an exploration benefit, so a scroll read at the entrance to an important site is the best way to use it."""),

c('Undermine Reality', '003000', 'BDD',
  """A creature within 500 feet attempts a Will save, and while it is quasi-real its Strikes deal half damage, it cannot critically succeed at skill checks, and saves against its spells and effects are one degree better. A success makes it quasi-real until the end of its next turn, a failure for a minute with a new save at the end of each of its turns, and a critical failure permanently; it has the incapacitation trait.""",
  """Undermine Reality weakens everything a creature does, halving its weapon damage and making its spells and abilities easier to resist, and even a successful save does so for a round. It targets Will, so it can go into a Spellstrike, which makes it a strong defensive payload against a brute or a spellcaster of Cyrus's level or below.

The incapacitation trait means that an enemy of more than twice its rank treats its save as one step better, so against the most powerful enemies only a failed save gives the one-round effect. It is a situational choice for a rank-8 slot, best against the strongest of a group of lesser foes.""",
  change='It halves the target\'s Strike damage and weakens its spells even on a successful save, rather than draining it slowly.'),

c('Astral Labyrinth', '000003', 'CBD',
  """For a day, an invisible astral maze fills an 80-foot burst within 120 feet, attempting to counteract mental effects that start inside it against anyone but Cyrus. Any creature teleporting or travelling extradimensionally into or out of the area attempts a Will save and is stunned even on a success, and on a failure it arrives at a point Cyrus chose and he is alerted; it has the incapacitation trait.""",
  """Astral Labyrinth is a day-long defence for a camp, a stronghold or a meeting place against teleporting attackers, summoned creatures and mental magic. It suits a night when the group expects to be hunted by powerful casters. It affects his own teleportation too, including Dimensional Assault, until rank 10 exempts him, so it should never cover a place where he means to fight. A scroll used when such a threat is known is the right way to carry it."""),

c('Call Fluxwraith', '044000', 'BDD',
  """Over three actions, Cyrus calls a fluxwraith within 100 feet until the end of his next turn. When it arrives, each enemy within 10 feet of it that fails a Will save vanishes into the future for 1d4 rounds; when it departs, each enemy within 60 feet that fails a Will save is frightened 2, or 4 on a critical failure, and slowed 1 for as long as it stays frightened.""",
  """Call Fluxwraith affects only enemies, which is rare for an effect of this size. Its departure reaches every enemy within 60 feet and leaves those that fail frightened 2 and slowed, which takes an action from each of them for several rounds, and its arrival removes nearby enemies from the fight for a few rounds. It has no incapacitation trait.

It takes a whole turn, so it cannot go into a Spellstrike, and all of its effects need failed Will saves. Against a large group of enemies with weak wills it is a strong use of a rank-9 slot.""",
  change='It frightens and slows every enemy within 60 feet that fails its save and removes nearby enemies for several rounds, without affecting allies.'),

c('Divinity Leech', '032000', 'CDD',
  """For as long as Cyrus sustains it, up to a minute, a creature within 30 feet that fails a Will save is fatigued. Each time it casts a divine spell during that time, he regains 6d6 Hit Points and it attempts another Will save, losing the spell and being stunned on a failure, or making the spell easier to resist on a success.""",
  """Divinity Leech is a strong answer to an enemy cleric, champion or other divine caster, since every divine spell it casts risks being lost and heals Cyrus as well. Against any other creature it only fatigues on a failed save. It targets Will, so it can go into a Spellstrike, but keeping it costs the action he needs for recharging. It is worth a slot only for a fight against a known divine caster."""),

c('Linnorm Sting', '301000', 'CDD',
  """Cyrus touches a creature for 2d12 piercing damage, and if it is hurt it attempts a Fortitude save against tor linnorm venom. A success deals 8d6 fire damage, while a failure afflicts it with the venom, which deals 8d6 or 12d6 fire damage and drains it each round for up to 10 rounds as long as it keeps failing its saves.""",
  """Linnorm Sting can go into a Spellstrike as a Fortitude payload, and its venom deals fire damage, so it can exploit a weakness to fire. Its first round is modest for rank 9, and the venom only adds up if the target keeps failing its saves, while poison immunity stops the affliction altogether. Rank-9 slots have more dependable Fortitude spells."""),

c('Trim the Blight', '100001', 'DDD',
  """A 60-foot cone clears supernatural blight from the terrain for an hour, easing difficult and hazardous blighted ground. Creatures that carry that blight, as the GM decides, take 12d10 spirit damage with a Fortitude save and on a failure have their reach reduced, and are sickened and slowed.""",
  """Trim the Blight is built for one region's supernatural corruption, and it harms only creatures that carry that blight. Outside that setting it has no target at all, so it is not worth a slot or an item."""),

c('Upheaval', '140022', 'BCD',
  """Stone pillars burst from the ground across a 150-foot burst within 500 feet, making the area difficult terrain. Pillars rise up to 60 feet from any 10-foot squares Cyrus chooses, and a creature on one must succeed at a Reflex save or fall off; structures and ceilings may collapse for 11d6 bludgeoning damage.""",
  """Upheaval can lift any group of enemies 60 feet into the air on pillars of his choosing. Those that fail their save fall the whole way and land prone, and those that succeed are stranded on top until they climb down a sheer pillar, so either result takes them out of the fight for a time. He chooses the squares, so his allies stay on the ground. It can also bring down fortifications.

The difficult terrain covers a huge area, including the ground he and his allies fight on, which hampers the movement Laughing Shadow relies on, and collapsing structures can be dangerous to everyone. Fliers are not troubled by it. It is a powerful spell for a large battle against grounded enemies.""",
  change='It strands or drops every enemy on the squares Cyrus chooses, which is strong control for a rank-9 slot.'),

c('Approximate', '000001', 'D--',
  """A cantrip that gives an instant estimate of how many objects of a named type are clearly visible within one cubic foot. The count is rounded to the largest digit, and disguised objects fool it.""",
  """Approximate counts things, such as coins in a pile, to a rough figure. It answers a question that rarely matters and that looking would usually answer too, so it is not worth one of his cantrip slots."""),
]
