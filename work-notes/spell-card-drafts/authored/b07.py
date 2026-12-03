import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Forgotten Lines', '000002', 'CCD',
  """Cyrus touches a text, or a fragment of a destroyed one, and learns one piece of information that was removed from it after it was written. At rank 6 he recovers everything missing on a chosen topic, and at rank 9 also what the writer chose not to set down.""",
  """Forgotten Lines recovers what has been censored, cut out or burned from a document, which can open a line of investigation that nothing else would. Cyrus is the group's scholar, so the occasions when it matters will usually fall to him. They are rare and come with time to prepare, so a scroll read when such a text turns up is the right way to use it."""),

c('Mutilate', '300000', 'CDD',
  """Cyrus cuts himself for 1d4 slashing damage and opens deeper wounds on a creature within 40 feet, dealing 5d8 slashing damage with a basic Fortitude save and 1d8 persistent bleed on a critical failure. Cast with three actions it affects a 5-foot burst instead; each rank adds 1d8 and 1 to the bleed.""",
  """Mutilate is a plain Fortitude payload for a Spellstrike, with slashing damage close to the standard at rank 4 and a little bleed on a critical failure. The cost to Cyrus is a trivial 1d4 damage. Its damage grows by only 1d8 a rank, so it falls behind from higher slots, and it has no further effect to set it apart from the other Fortitude spells at its rank. It is a serviceable choice when no stronger Fortitude spell is available.""",
  change='The cost to Cyrus is only 1d4 damage; it is a plain Fortitude payload with damage close to the standard at rank 4.'),

c('Necrotic Radiation', '100001', 'DDD',
  """For 24 hours, an object or a 10-foot square Cyrus touches deals 2d6 void damage to any creature that ends its turn holding the object or standing in the area. Cast on an object someone is holding, the holder's Reflex save can shorten this to a minute or 10 minutes; every second rank adds 1d6.""",
  """Necrotic Radiation turns an object or a small area into a slow hazard. The damage is very low for a rank-4 slot, it does nothing to undead or constructs, and anyone who notices it can simply put the object down or step out of the square. It has no use in a fight and only a sinister one outside it.""",
  change='2d6 void damage for ending a turn in one square or holding an object is too little for a rank-4 slot.'),

c('Procyal Philosophy', '000300', 'BCD',
  """For a minute, an image of a procyal floats beside one creature within 120 feet and prepares to Aid it each round, as though it had a reaction of its own, using Cyrus's spell DC minus 10 as its bonus. He can move it to a different creature with a free action.""",
  """Procyal Philosophy gives one creature an extra Aid every round for a minute without costing anyone a reaction. The procyal's bonus is his spell DC minus 10, so from level 9 its Aid fails only on a natural 1 and critically succeeds more often than not, giving the target +1 or +2 to one attack roll or check each round. Cast on himself, that means a better chance to hit and to score a critical hit with each Spellstrike, and because it is a circumstance bonus it adds to status bonuses such as Heroism or Kgalaserke's Axes.

It costs two actions, which is a whole turn's worth with a Stride, and the bonus applies to only one roll each round. Out of a fight, the same bonus helps an ally through a difficult skill check. It is a good use of a rank-4 slot in a long fight against a single strong enemy.""",
  change='The procyal Aids one roll each round for a minute, which amounts to +1 or +2 on a Spellstrike every turn.'),

c("Ranage's Circle", '034000', 'BDD',
  """Telling the tale of Ranage, Cyrus makes every square around a creature within 30 feet difficult terrain for a minute, and the creature attempts a Fortitude save. A success leaves it clumsy 1 until it moves, a failure leaves it clumsy 2 and immobilized in rock until it Escapes, and a critical failure clumsy 2 and restrained.""",
  """Ranage's Circle is a strong single-target payload for a Spellstrike, because it targets Fortitude and has an effect even on a successful save. On a failure the enemy is held in place within Aspera's reach and its AC and Reflex are lowered by 2 until it breaks free and moves, which makes it easier to hit and easier to Trip. The difficult terrain around it slows allies who want to stand beside it, but Cyrus attacks from two squares away and is not affected.

It has the linguistic trait, so it works only on a creature that understands the language he speaks, which leaves out animals, mindless creatures and many monsters. Against intelligent enemies it is one of the better control spells at rank 4.""",
  change='It immobilizes and makes clumsy on a failed Fortitude save and still makes clumsy on a success, rather than being a protective circle.'),

c("Sage's Curse", '002000', 'DDD',
  """A creature Cyrus touches attempts a Will save, and for 10 minutes on a success, or permanently on a failure, it rolls twice and takes the worse result on Arcana, Lore, Occultism and Society checks. A successful Recall Knowledge gives it one true and one false fact, and on a critical failure all its Recall Knowledge checks are a degree worse.""",
  """Sage's Curse muddles an enemy's knowledge, which almost never matters in a fight and only occasionally outside one, such as against a rival scholar or an enemy who must identify something. A rank-4 slot is too much for that.""",
  change='Hampering knowledge checks almost never matters in a fight or outside one, so it is not worth a rank-4 slot.'),

c('Steal Voice', '030001', 'BCD',
  """Cyrus takes away a creature's voice on a Fortitude save, leaving it unable to speak, make vocal sounds or take auditory actions until the end of its next turn on a success, for a minute on a failure or permanently on a critical failure. While it is voiceless he can make his own voice sound like the target's; it has the incapacitation trait, and the target is then immune for a minute.""",
  """Steal Voice is a strong answer to an enemy spellcaster. In the remaster rules, being unable to speak prevents spellcasting for most casters, so even on a successful save the target loses its spells until the end of its next turn, and on a failure for a minute. It targets Fortitude, which is usually a caster's weakest save, and it can go into a Spellstrike. The ability to speak in the target's voice also gives it uses in deception.

It has the incapacitation trait, so an enemy of more than twice the spell's rank treats its save as one step better, which makes it far weaker against a powerful caster unless it is cast from a high slot.""",
  change='Being voiceless stops most spellcasting, so even a successful save silences an enemy caster for a round.'),

c('Stonesense', '000001', 'DDD',
  """For as long as Cyrus sustains it, up to a minute, he gains imprecise tremorsense out to 100 feet, but only through natural stone. It takes three actions to cast.""",
  """Stonesense tells Cyrus where creatures are moving through natural stone, which helps in caves and nowhere else. It costs a whole turn and an action every round, and it says nothing about creatures on worked stone, wood or earth. It is too narrow for a rank-4 slot.""",
  change='A whole turn and an action each round for tremorsense through natural stone only is too narrow for a rank-4 slot.'),

c('Swarming Wasp Stings', '302000', 'CDD',
  """Wasp stings fill a 10-foot burst within 30 feet, dealing 1d6 piercing damage to each creature. Each creature hit attempts a Fortitude save, taking 2d6 poison damage on a success or contracting a venom on a failure that deals poison damage and makes it clumsy for up to 6 rounds.""",
  """Swarming Wasp Stings works through Expansive Spellstrike, and the venom keeps hurting and making enemies clumsy for several rounds after a failed save, which lowers their AC for the whole group. Its first round of damage is small, much of the rest depends on further failed saves, and poison immunity is common among undead, constructs and elementals. It is a modest area spell for a rank-4 slot."""),

c('Vision of Beauty', '021000', 'CDD',
  """A creature within 60 feet sees a vision of perfect beauty at a spot Cyrus chooses and attempts a Will save. A success leaves it stupefied 1 for a round; a failure also makes it walk straight toward the vision for a round and then be fascinated for a round, and a critical failure makes it stupefied 2 and fascinated for a minute; it has the incapacitation trait, and every second rank adds a target.""",
  """Vision of Beauty can make an enemy walk where Cyrus wants it, such as out of a doorway, away from an ally or past him so that it provokes Reactive Strike, and leave it fascinated afterwards. It can go into a Spellstrike, since it targets Will. The movement lasts only a round, fascination ends when anyone acts against the target, and the incapacitation trait makes its stronger results unlikely against an enemy of more than twice its rank. It is a narrow use of a rank-4 slot."""),
]
