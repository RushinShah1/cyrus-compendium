import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Wooden Fists', '000100', 'DDD',
  """For a minute, Cyrus's arms swell into tree trunks, and his fists deal 1d6 bludgeoning damage, lose the nonlethal trait and gain reach. At ranks 3, 7 and 9 they also become magical striking, greater striking and major striking weapons, with longer durations at the higher ranks.""",
  """Wooden Fists improves unarmed attacks, and Cyrus fights with Aspera, which already has reach and better runes. Using his fists would mean letting go of his weapon and losing Spellstrike's best delivery, so the spell has no place in his fighting."""),

c('Banishing Touch', '200030', 'DDD',
  """A mythic touch spell that makes a melee spell attack at mythic proficiency, dealing bludgeoning damage and launching the target into the air and away from Cyrus, so that it takes falling damage. Spending more actions increases the damage and distance, and higher ranks increase both further.""",
  """Banishing Touch needs mythic proficiency and mythic power, which Cyrus does not have, so he cannot cast it as written. Without that, its attack would use a proficiency he lacks, and its effect, throwing an enemy out of his reach, is the opposite of what a reach fighter wants."""),

c('Befitting Attire', '000003', 'CBC',
  """For an hour, up to five willing creatures within 30 feet appear dressed for an occasion Cyrus imagines, with their clothing and worn items, armour included, shaped by illusion to suit it. Anyone who touches or closely examines the attire can try to disbelieve it; at ranks 4 and 5 it covers 20 and 100 creatures.""",
  """Befitting Attire lets the whole group walk into a ball, a temple or a court audience looking the part while still wearing their armour, which is exactly what a group that negotiates by day and fights by night needs. It does not change faces or hide weapons that are carried rather than worn, and anyone who touches the illusion may see through it. It is a spell for a planned social occasion, so a scroll or wand is the right way to have it.""",
  change='It lets the group wear their armour, disguised as fine clothing, into a social occasion, which is a real benefit rather than a cosmetic one.'),

c('Bone Spray', '400000', 'CDD',
  """A 15-foot cone of bone shards deals 2d10 piercing damage and 1 persistent bleed damage to every creature in it with a basic Reflex save. Each rank adds 1d10 and 1 to the bleed.""",
  """Bone Spray is a plain damage cone that works through Expansive Spellstrike, which lets Cyrus aim it away from his allies from beside his target. Its damage is fair at rank 2 but grows by only 1d10 a rank, the bleed means nothing to undead and constructs, and the cone is short enough to reach only two or three enemies. It adds nothing beyond damage, so other rank-2 area spells usually serve better."""),

c('Brine Dragon Bile', '300000', 'CDD',
  """A reaction when a creature within 30 feet takes damage from a slashing or piercing attack, or one that causes persistent bleed: Cyrus makes a ranged spell attack against it, and on a hit it takes 2d6 persistent acid damage. Every second rank adds 2d6.""",
  """Brine Dragon Bile triggers on Aspera's own slashing Strikes as well as on his allies' attacks, so it adds persistent acid damage after a hit for no actions. It costs his reaction, though, and using it on his own turn leaves him without Reactive Strike until his next one. The attack uses his spell attack modifier, which is lower than Aspera's, and the damage, while fair for the slot, is the kind he can usually deal with his Spellstrike instead. It is a minor option for a spare low slot."""),

c('Burrow Ward', '010000', 'DDD',
  """For as long as Cyrus sustains it, up to a minute, the earth in a 15-foot emanation around him cannot be burrowed through by creatures that cannot burrow through stone, and those already underground there must save or be pushed to the surface. Creatures that can burrow through stone treat it as difficult terrain; at rank 5 the emanation is 30 feet.""",
  """Burrow Ward stops burrowing enemies from emerging beside Cyrus, which matters only against enemies that attack from underground. That is too narrow a threat to prepare for, and keeping it costs the action he needs for recharging his Spellstrike."""),

c('Cauterize Wounds', '000100', 'CCD',
  """For a minute, up to five willing creatures within 60 feet can each take 1 fire damage to attempt to recover from persistent bleed damage at the lower DC for particularly effective help. With a single action during that time, Cyrus can repeat this for one of them.""",
  """Cauterize Wounds ends bleeding on several allies at once, which matters against enemies that deal heavy bleed damage. Bleeding usually ends on its own within a round or two, and healing or First Aid deals with it too, so it is worth a scroll for a fight against such an enemy rather than a slot."""),

c('Clad in Metal', '000201', 'BCD',
  """For a minute, a metal object of up to 5 Bulk, unattended or held by a willing creature, takes on the surface of a precious metal such as cold iron or silver, as long as the resulting item would be level 2 or lower. It gains the metal's special properties, such as triggering weaknesses to cold iron; each rank raises the maximum level by 2.""",
  """Clad in Metal makes Aspera count as cold iron or silver for a whole fight, so that every Strike and every Spellstrike against a demon, devil, fey or lycanthrope triggers its weakness. In a Spellstrike the Strike's and the spell's damage are combined for weaknesses, so the bonus applies once to a large total. That is worth a slot against such enemies, and Needle Darts does not replace it, since it applies the material only to its own damage.

The limit applies to the grade of the precious metal, which rises with the spell's rank, and the grade must be able to hold Aspera's runes. Until level 11 his runes are level 8 or lower, so a rank-2 casting gives low-grade metal that holds them. From level 12, when greater striking arrives, he needs a rank-6 casting for standard grade, and once any rune is above level 15 he needs a rank-9 casting for high grade. The spell therefore costs more of his slots as he levels, but it stays available.""",
  change='Cast at a rank whose grade holds Aspera\'s runes, it makes every Strike count as cold iron or silver for a fight, which is valuable against fiends and fey.'),

c('Cleanse Air', '000002', 'CCD',
  """For a minute, the air in a 30-foot burst within 120 feet is purified of inhaled poisons, pollution and similar contaminants, and no further contamination can enter it. Higher ranks enlarge the area, up to a mile at rank 9.""",
  """Cleanse Air clears smoke, poisonous gas or foul air from an area, which can protect the group in a fire, in a poisoned mine or against an enemy that relies on inhaled poison. Whether it removes the clouds created by spells is less clear, since it attempts no counteract check. It is a spell for a known hazard, so a scroll is the right way to carry it."""),

c('Confetti Cloud', '010200', 'CDD',
  """For a minute, a storm of confetti fills a burst within 90 feet, 5, 10 or 15 feet across depending on the one, two or three actions spent. Creatures inside are concealed, creatures outside are concealed to those inside, and those inside take −2 to Perception checks to hear.""",
  """Confetti Cloud can conceal Cyrus or an ally for a single action, which makes attacks against them miss one time in five, or cover a group's retreat. The concealment works both ways, so his own Strikes against enemies outside the cloud suffer the same flat check, and it does nothing that Blur does not do better for a lone fighter. It is a narrow use of a rank-2 slot."""),
]
