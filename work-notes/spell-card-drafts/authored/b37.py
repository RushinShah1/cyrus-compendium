import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Variable Gravity', '000110', 'CCD',
  """For 5 minutes, Cyrus can switch between low, normal and high gravity for himself with a single action. Low gravity doubles his jumps and reduces falling damage, while high gravity makes him encumbered but gives +2 against forced movement and being knocked prone and halves how far he is moved; at rank 6 it lasts an hour.""",
  """Variable Gravity helps Cyrus leap a chasm or survive a fall in low gravity, or stand firm against an enemy that shoves and trips in high gravity. The high-gravity setting makes him encumbered, which slows him and makes him clumsy, so it costs more than it gives in most fights. It is an occasional tool for difficult terrain that a scroll covers."""),

c("Ymeri's Mark", '303002', 'BDD',
  """Cyrus brands a creature he touches with a fiery mark that leaves it fatigued and unable to recover, and lets him sense its direction while they share a plane. It lasts a minute on a successful Fortitude save, a week on a failure and indefinitely on a critical failure, and at any time he can dismiss the spell to make the mark explode for 5d6 fire damage in a 10-foot emanation with a basic Reflex save; each rank adds 2d6.""",
  """Ymeri's Mark does something on any result but a critical success. It can go into a Spellstrike as a Fortitude payload, the target is fatigued at once, lowering its AC and saves by 1 for the rest of the fight, and later in the fight Cyrus can spend one action to detonate the mark and burn the target and everything around it. If the target fails its save, the mark also lets him track it for a week, which suits an enemy who is expected to escape.

The explosion's damage is modest for rank 4 and catches allies standing beside the target, so he chooses the moment to detonate with care. It is a good all-round payload for a rank-4 slot.""",
  change='It fatigues the target even on a successful save, adds a burst he can detonate later and tracks a target that fails, all through a Spellstrike.'),

c("Bandit's Doom", '100001', 'CCD',
  """Over 30 minutes, Cyrus wards an item of 2 Bulk or less for a month, so that anyone except up to 10 creatures he chooses who tries to take it takes 8d8 mental damage and becomes doomed, depending on a Will save, after which the spell ends. Only one can be active at a time; every second rank adds 2d8.""",
  """Bandit's Doom protects one valuable possession, such as Aspera, a relic or a document, from theft for a month, and punishes the thief severely. It works only once and only against someone taking the item, not against an enemy who simply attacks, so it is protection against a particular worry rather than a regular need. A scroll cast during downtime covers it."""),

c('Belittling Boast', '003000', 'CDD',
  """Cyrus boasts about one kind of attack roll or a single skill and attempts to Demoralize every enemy within 30 feet with an Intimidation check. Each enemy frightened by it also takes −1 to the boasted roll for a minute, and if any are frightened, he gains +1 to it for a minute; at rank 8 these become 2.""",
  """Belittling Boast can frighten every enemy around Cyrus with one check, which would be a strong group debuff for a character built around Intimidation. Cyrus is not: his Charisma is low and Intimidation is not one of the skills he raises, so the check will often fail against enemies of his level. It is a poor use of a rank-5 slot for him."""),

c('Black Tentacles', '242000', 'BDD',
  """Over three actions, black tentacles fill a 20-foot burst beside a surface within 120 feet for a minute. Cyrus makes a spell attack against each creature's Fortitude DC, grabbing those he beats and dealing 3d6 bludgeoning damage, and the tentacles try again on any creature ending its turn there and crush those already held for 1d6; the Escape DC is his spell DC.""",
  """Black Tentacles can hold a whole group in place for the length of a fight with no upkeep. A grabbed enemy is off-guard to everyone, which turns on Laughing Shadow's extra damage, cannot move away, and has to spend actions escaping, while new tentacles keep grabbing anyone who stays in the area. The checks use his spell attack modifier against Fortitude, which suits enemies that rely on agility.

It takes a whole turn, so it cannot go into a Spellstrike, and it grabs his allies as readily as his enemies, so it belongs in the first round against a group that has not yet closed with his side. Cast at the right moment it can decide a fight.""",
  change='It holds a whole group grabbed and off-guard for a minute without upkeep, which is strong enough to justify a turn in the first round.'),

c('Bottle Memory', '000003', 'CCD',
  """Over 10 minutes, Cyrus extracts up to an hour of memory from a creature he touches, unless it succeeds at a Will save, and stores it in a fragile glass bottle; a willing creature can choose to fail. Anyone who drinks the bottle relives the memory, is stunned 1, and remembers it as their own.""",
  """Bottle Memory lets Cyrus take a witness's memory of an event and experience it himself, or show it to someone else, which can settle a dispute or uncover a crime. It also removes the memory from the target, which can protect a secret or conceal what the group has done. It is a tool for investigation and intrigue, best carried as a scroll."""),

c('Brimstone Rain', '520000', 'CDD',
  """Over three actions, brimstone erupts in a 20-foot burst within 120 feet, dealing 8d6 fire damage with a basic Reflex save. For a minute the area is difficult terrain, and breathing creatures that start their turn there take 2d6 persistent poison damage on a failed Fortitude save, and are sickened on a critical failure; each rank adds 1d6 and 1d6.""",
  """Brimstone Rain deals heavy damage across a large area and keeps hurting and slowing anyone who stays in it. It takes a whole turn to cast, so it cannot go into a Spellstrike, and Fireball heightened to rank 5 deals more immediate damage for two actions. Its lingering effects affect allies who enter the area too. It is a choice only for a fight where enemies are expected to stay in one place."""),

c('Calcium Rain', '520000', 'BDD',
  """Bone shards rain down on a 30-foot burst within 60 feet, dealing 10d4 piercing damage and 5 persistent bleed damage to each creature with a basic Reflex save. Each rank adds 2d4 and 1 to the bleed.""",
  """Calcium Rain matches heightened Fireball's damage once the bleed is counted, over an even larger area, and its piercing damage avoids the fire resistance that so often blunts Fireball. The burst is far too large for Expansive Spellstrike without catching Cyrus and his allies, and its range is short for such a large area, so it is cast directly at a group before the two sides meet. Undead and constructs ignore the bleed.""",
  change='It matches heightened Fireball\'s damage over a larger area, which makes it as good a choice for the same role.'),

c('Chromatic Wall', '030000', 'CCD',
  """Over three actions, Cyrus creates an opaque wall of light 60 feet long and 30 feet high within 120 feet for 10 minutes, in a random colour. Each colour damages and hinders creatures and effects passing through in its own way, such as destroying arrows, blocking energy or blocking poison, and each can be removed only by one particular spell; from rank 7 it lasts an hour and can have stronger colours.""",
  """Chromatic Wall blocks sight across a large stretch and damages anything that passes through it, which can divide a battle or cover a retreat. Its effect depends on a die roll, so Cyrus cannot be sure it will stop the attacks the enemy relies on, and creatures can still walk through it. Wall of Stone and Wall of Ice block movement outright from the same rank, so this is the weaker choice."""),

c('Cone of Cold', '600000', 'BDD',
  """Icy cold fills a 60-foot cone, dealing 12d6 cold damage with a basic Reflex save. Each rank adds 2d6.""",
  """Cone of Cold deals heavy cold damage across a very long cone, and through Expansive Spellstrike the cone starts beside his target and can be aimed away from his allies to cover most of a battlefield. It deals slightly more damage than Howling Blizzard, which replaced it in the remaster, but has no difficult terrain and no burst option. It offers nothing but damage, and cold is sometimes resisted, but against a group it is a sound choice for a rank-5 slot.""",
  change='Graded on its merits as a legacy spell, it deals more damage than Howling Blizzard, which is graded B.'),
]
