import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c("Prophet's Luck", '003300', 'BCD',
  """A reaction cast when Cyrus or a creature within 60 feet attempts a save against an obvious threat: he predicts success or failure, and the target gains +1 to that save or takes −1 on it. Afterwards he gains +1 to his saves for 10 minutes if the prediction was right, or the target takes −1 to its saves for 10 minutes if it was wrong; the bonus and penalty rise to 2 at rank 6 and 3 at rank 9.""",
  """Prophet's Luck is a reaction that leaves a lasting benefit whichever way the prediction goes. Cast when an enemy attempts a save, especially against the spell in a Spellstrike, Cyrus predicts failure. The enemy takes −1 on that save. Afterwards, either Cyrus gains +1 to his saves for 10 minutes or the enemy takes −1 to its saves for 10 minutes. Both last the whole fight, and the second makes every later spell more likely to land. Heightened to rank 6, the bonus and penalty become 2.

It costs his reaction, so on a turn when Reactive Strike is likely he must choose. The penalty is a status penalty, so it adds nothing while the enemy is frightened by an amount at least as large. A scroll or wand would have to be in his hand when the save is made, which Aspera in both hands does not allow, so the spell belongs in a slot.""",
  change='Its lasting bonus or penalty works whichever way the prediction goes, which the old reason missed.',
  flag="Rushin's draft, with two refinements the rules text requires: the penalty is a status penalty that overlaps frightened, and the scroll and wand grades are lowered from B and C to C and D because a reaction cast from an item needs the item already in hand. Rushin thinks the spellbook grade is B or A; B is kept here pending his decision."),

c('Ancient Dust', '400000', 'C--',
  """A cantrip that coughs a 15-foot cone of grave dust, dealing void damage equal to Cyrus's Intelligence modifier plus 1 persistent void damage on a basic-style Fortitude save. Every second rank adds 1d6 to the initial damage and 1 to the persistent damage; it does nothing to undead or constructs.""",
  """Ancient Dust is a cantrip cone, which is rare, and through Expansive Spellstrike the cone starts beside his target and can be aimed away from Cyrus and his allies. At low levels its damage is close to that of an attack cantrip on each creature it reaches, so against two or three living enemies standing together it deals more in total than Gouging Claw on one. Because it uses a save, the target still takes damage when the Strike misses.

Its damage grows by only 1d6 every second rank, so by the middle levels it falls well behind his single-target cantrips, and it does nothing to undead or constructs. It is worth one of his cantrip slots in the early levels on days when groups of living enemies are expected.""",
  change='It deals void damage in a cone rather than blinding, which makes it a usable area cantrip for Expansive Spellstrike at low levels.'),

c('Bramble Bush', '120000', 'D--',
  """A cantrip that grows a thorned bush in a single 5-foot square within 30 feet, dealing 1d4 piercing damage with a basic Reflex save. Until his next turn the square is difficult and hazardous terrain, and a creature entering it takes the damage again.""",
  """Bramble Bush affects one square, and its area is a cube, so Expansive Spellstrike does nothing with it and a Spellstrike affects only the target. Its damage is the lowest of any damage cantrip, and the difficult terrain lasts only until his next turn and only troubles a creature that chooses to enter the square. Caustic Blast already covers a larger area for more damage, so this has no place among his cantrips.""",
  change='One square of 1d4 damage and a round of difficult terrain does less than Caustic Blast, which is itself rated C.'),

c('Torturous Trauma', '401000', 'C--',
  """A cantrip that batters the internal organs of a living creature within 30 feet for 1d4 bludgeoning damage plus Cyrus's Intelligence modifier, as nonlethal damage with a basic Fortitude save. A critical failure also leaves the target fatigued until his next turn; creatures without internal organs are unaffected.""",
  """Torturous Trauma is a Fortitude cantrip that adds his Intelligence modifier to its dice, so it deals a little more than Frostbite on every cast, and as a save spell it still works when the Strike misses. A critical failure makes the target fatigued, which lowers its AC and saves until his next turn.

It has two drawbacks. It does nothing to undead, constructs and other creatures without internal organs, which Frostbite still damages. Its damage is also nonlethal, which suits a fight where the group wants prisoners and makes no difference otherwise. It is a reasonable swap for Frostbite on a day of living enemies, but not one to keep in his five cantrips."""),

c('Admonishing Ray', '300000', 'CDD',
  """A ray within 60 feet that makes a spell attack and deals 2d6 bludgeoning damage, doubled on a critical hit, as nonlethal damage. Each rank adds 2d6.""",
  """Admonishing Ray is a plain attack spell, so through a Spellstrike it uses Aspera's attack roll and doubles on a critical hit. Its damage grows by 2d6 each rank and keeps pace with the better attack spells, but it has no other effect, and the damage is nonlethal. Briny Bolt deals the same damage and blinds the target as well, so Admonishing Ray only earns a slot on a day when the group needs to take an enemy alive and has no other way to do it."""),

c('Airburst', '010020', 'DDD',
  """A one-action burst of wind in a 5-foot emanation that pushes small unattended objects away and forces Large or smaller creatures, allies included, to attempt Fortitude saves. On a success a creature takes −2 to checks made with reactions until the end of his turn, on a failure it is also pushed 5 feet, and on a critical failure it is pushed and can't use reactions; at rank 4 the area and push become 10 feet.""",
  """Airburst pushes adjacent creatures 5 feet away, which for a fighter with 10 feet of reach would leave an enemy he can still hit but that can no longer hit him. A Step achieves the same thing for the same action without a save or a slot, and it never moves his allies. The penalty to reactions helps him move or cast past adjacent enemies afterwards, but the stronger effect needs a critical failure. It does nothing that his ordinary movement does not already do, so it is not worth a slot.""",
  change='A Step gives Cyrus the same distance from adjacent enemies for the same action, with no save and no slot.'),

c('Aqueous Blast', '510000', 'CDD',
  """For one action Cyrus gathers water around his fist, and for the rest of his turn he can spend single actions to make ranged spell attacks within 30 feet for 2d8 bludgeoning damage each. A critical hit knocks the target prone; each rank adds 1d8.""",
  """Aqueous Blast gives Cyrus a ranged attack for each action he has left, so one turn can hold two blasts at 30 feet. The spell itself has no attack roll, which means it cannot be delivered through a Spellstrike, and each blast uses his spell attack modifier rather than Aspera's, with the multiple attack penalty applying to the second. Its damage is good for a rank-1 slot but grows by only 1d8 a rank.

That makes it a way to fight an enemy he cannot reach, such as a flyer or a creature across a gap, for a whole turn. Laughing Shadow's mobility and Dimensional Assault usually get him into reach instead, so it is worth a low slot only when the enemies are expected to stay out of reach."""),

c('Elysian Whimsy', '020000', 'CDD',
  """A spell against one creature within 30 feet that, on a failed Will save, gives it a random urge: to dance with a reduced Speed, to sing, to help someone else perform, or to give away a valuable item. Most results cost the target its first action on its next turn, or its whole turn on a critical failure; it has the incapacitation and mental traits.""",
  """Elysian Whimsy can go into a Spellstrike, since it targets Will, and on a failed save it usually costs the enemy an action. Which effect it has is decided by a die, and one of the four results only reduces the target's Speed for a round. It does nothing on a successful save, and the incapacitation trait means that any enemy above level 2 treats its save as one step better unless the spell comes from a higher slot. Command does the same kind of thing with an effect he chooses, so this is a slot worth spending only for its novelty."""),

c('Exchange Image', '000003', 'CBC',
  """Cyrus touches another humanoid and the two of them swap appearances, as a rank-1 illusory disguise that copies each other's looks but not voices. A willing or unconscious target is treated as critically failing its Will save, so the exchange lasts 24 hours; an unwilling target that fails gives an hour, and one that succeeds a minute.""",
  """Exchange Image lets Cyrus take on the exact appearance of a particular person at rank 1, which Illusory Disguise cannot do until rank 3. The classic use is to take the place of a guard or official who has been knocked out, while the unconscious body is made to look like him, and with a willing or unconscious target the exchange lasts a full day. The spell also counts as a disguise for the Impersonate use of Deception and gives the usual bonus to keep it up.

It does not change his voice, so it works best where he can avoid talking or where no one knows the person well, and he has to be able to touch the person he copies. It is a spell for a planned infiltration rather than for daily preparation, so a scroll carried for that purpose is the best way to have it."""),

c('Flense', '301000', 'CDD',
  """A touch spell that makes a spell attack against a living or undead creature for 2d6 slashing damage, or strips the flesh from a corpse. A critical hit doubles the damage and adds 1d4 persistent bleed to a living creature, or leaves an undead creature enfeebled 1 for a minute; creatures without flesh are immune, and each rank adds 2d6.""",
  """Flense is an attack spell, so a Spellstrike carries its touch to the end of Aspera's reach and uses the Strike's roll. Its damage matches the better attack spells at each rank, and on a critical hit it adds bleed to a living target or a minute of enfeebled to an undead one. It does nothing to skeletons, constructs, elementals and other creatures without flesh. Briny Bolt deals the same damage and blinds on every hit, so Flense offers too little in addition to justify a slot."""),
]
