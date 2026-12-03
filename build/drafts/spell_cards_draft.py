"""Draft cards for the arcane spells listed under "Other arcane spells at this rank".

Drafted 3 December 2026 for review with Rushin; not yet wired into the build. Adventure-path entries come first,
then the remaining entries by rank. Each call matches spell_evals10.py, so the module can be imported after it.
"""
from spell_evals_base import E


def n(name, ratings, grades, text):
    E[name] = (ratings, grades, '\n\n'.join(' '.join(p.split()) for p in text.strip().split('\n\n')))


# ───────────────────────── batch 01: adventure-path entries ─────────────────────────
n("Prophet's Luck", '003300', 'BCD', """Prophet's Luck is a reaction that leaves a lasting benefit whichever way the prediction goes. Cast when an enemy attempts a save, especially against the spell in a Spellstrike, Cyrus predicts failure. The enemy takes −1 on that save. Afterwards, either Cyrus gains +1 to his saves for 10 minutes or the enemy takes −1 to its saves for 10 minutes. Both last the whole fight, and the second makes every later spell more likely to land. Heightened to rank 6, the bonus and penalty become 2.

It costs his reaction, so on a turn when Reactive Strike is likely he must choose. The penalty is a status penalty, so it adds nothing while the enemy is frightened by an amount at least as large. A scroll or wand would have to be in his hand when the save is made, which Aspera in both hands does not allow, so the spell belongs in a slot.""")

n('Ancient Dust', '400000', 'C--', """Ancient Dust is a cantrip cone, which is rare, and through Expansive Spellstrike the cone starts beside his target and can be aimed away from Cyrus and his allies. At low levels its damage is close to that of an attack cantrip on each creature it reaches, so against two or three living enemies standing together it deals more in total than Gouging Claw on one. Because it uses a save, the target still takes damage when the Strike misses.

Its damage grows by only 1d6 every second rank, so by the middle levels it falls well behind his single-target cantrips, and it does nothing to undead or constructs. It is worth one of his cantrip slots in the early levels on days when groups of living enemies are expected.""")

n('Bramble Bush', '120000', 'D--', """Bramble Bush affects one square, and its area is a cube, so Expansive Spellstrike does nothing with it and a Spellstrike affects only the target. Its damage is the lowest of any damage cantrip, and the difficult terrain lasts only until his next turn and only troubles a creature that chooses to enter the square. Caustic Blast already covers a larger area for more damage, so this has no place among his cantrips.""")

n('Torturous Trauma', '401000', 'C--', """Torturous Trauma is a Fortitude cantrip that adds his Intelligence modifier to its dice, so it deals a little more than Frostbite on every cast, and as a save spell it still works when the Strike misses. A critical failure makes the target fatigued, which lowers its AC and saves until his next turn.

It has two drawbacks. It does nothing to undead, constructs and other creatures without internal organs, which Frostbite still damages. Its damage is also nonlethal, which suits a fight where the group wants prisoners and makes no difference otherwise. It is a reasonable swap for Frostbite on a day of living enemies, but not one to keep in his five cantrips.""")

n('Admonishing Ray', '300000', 'CDD', """Admonishing Ray is a plain attack spell, so through a Spellstrike it uses Aspera's attack roll and doubles on a critical hit. Its damage grows by 2d6 each rank and keeps pace with the better attack spells, but it has no other effect, and the damage is nonlethal. Briny Bolt deals the same damage and blinds the target as well, so Admonishing Ray only earns a slot on a day when the group needs to take an enemy alive and has no other way to do it.""")

n('Airburst', '010020', 'DDD', """Airburst pushes adjacent creatures 5 feet away, which for a fighter with 10 feet of reach would leave an enemy he can still hit but that can no longer hit him. A Step achieves the same thing for the same action without a save or a slot, and it never moves his allies. The penalty to reactions helps him move or cast past adjacent enemies afterwards, but the stronger effect needs a critical failure. It does nothing that his ordinary movement does not already do, so it is not worth a slot.""")

n('Aqueous Blast', '510000', 'CDD', """Aqueous Blast gives Cyrus a ranged attack for each action he has left, so one turn can hold two blasts at 30 feet. The spell itself has no attack roll, which means it cannot be delivered through a Spellstrike, and each blast uses his spell attack modifier rather than Aspera's, with the multiple attack penalty applying to the second. Its damage is good for a rank-1 slot but grows by only 1d8 a rank.

That makes it a way to fight an enemy he cannot reach, such as a flyer or a creature across a gap, for a whole turn. Laughing Shadow's mobility and Dimensional Assault usually get him into reach instead, so it is worth a low slot only when the enemies are expected to stay out of reach.""")

n('Elysian Whimsy', '020000', 'CDD', """Elysian Whimsy can go into a Spellstrike, since it targets Will, and on a failed save it usually costs the enemy an action. Which effect it has is decided by a die, and one of the four results only reduces the target's Speed for a round. It does nothing on a successful save, and the incapacitation trait means that any enemy above level 2 treats its save as one step better unless the spell comes from a higher slot. Command does the same kind of thing with an effect he chooses, so this is a slot worth spending only for its novelty.""")

n('Exchange Image', '000003', 'CBC', """Exchange Image lets Cyrus take on the exact appearance of a particular person at rank 1, which Illusory Disguise cannot do until rank 3. The classic use is to take the place of a guard or official who has been knocked out, while the unconscious body is made to look like him, and with a willing or unconscious target the exchange lasts a full day. The spell also counts as a disguise for the Impersonate use of Deception and gives the usual bonus to keep it up.

It does not change his voice, so it works best where he can avoid talking or where no one knows the person well, and he has to be able to touch the person he copies. It is a spell for a planned infiltration rather than for daily preparation, so a scroll carried for that purpose is the best way to have it.""")

n('Flense', '301000', 'CDD', """Flense is an attack spell, so a Spellstrike carries its touch to the end of Aspera's reach and uses the Strike's roll. Its damage matches the better attack spells at each rank, and on a critical hit it adds bleed to a living target or a minute of enfeebled to an undead one. It does nothing to skeletons, constructs, elementals and other creatures without flesh. Briny Bolt deals the same damage and blinds on every hit, so Flense offers too little in addition to justify a slot.""")


# ───────────────────────── batch 02: adventure-path entries ─────────────────────────
n('Glowing Trail', '000001', 'DDD', """Glowing Trail marks the way he has come, so he can find his way back through a maze, a cave system or a fog, or leave a path for allies to follow. The invisible version can be seen only by him, which keeps enemies from following it. Chalk marks and a rope do the same job in most places, and the spell has no use in a fight, so it is not worth a slot or an item.""")

n('Gritty Wheeze', '302000', 'CDD', """Gritty Wheeze is a cone, so it works with Expansive Spellstrike and can be aimed away from his allies from beside the target. Its damage is low for an area spell and grows by only 2d4 a rank, and the dazzled condition on a failure lasts only a round, which gives each enemy a small chance to miss with one turn's attacks. It targets Fortitude where most cones target Reflex, which is its one distinction. It is a weak choice for a rank-1 slot, which Sure Strike usually takes.""")

n('Personal Rain Cloud', '100200', 'CDD', """Personal Rain Cloud has two uses. Cast on Cyrus or an ally, it gives a small resistance to fire for a minute, which at rank 1 is too little to matter but reaches 10 from a rank-5 slot. Cast on an enemy with a weakness to water, it deals that weakness every turn for a minute unless the enemy succeeds at its save, which is rarely much damage. Neither use is common enough to justify a slot, and Resist Energy gives more resistance, to any one element, for ten times as long.""")

n('Reed Whistle', '000100', 'DDD', """Reed Whistle turns Point Out into a reaction and adds a bonus to finding the creature, which helps his allies against an invisible or hidden enemy that he has located. It costs his reaction, which he would sooner keep for Reactive Strike, and it only matters when he can sense an enemy that his allies cannot. That situation is too rare to prepare for, so it is not worth a slot or an item.""")

n('Scorching Blast', '500000', 'CDD', """Scorching Blast gives Cyrus a fire attack at 30 feet for each action he has left after casting it, so one turn can hold two blasts. The spell itself has no attack roll, so it cannot go into a Spellstrike, and each blast uses his spell attack modifier rather than Aspera's, with the multiple attack penalty applying to the second. Its damage is good at rank 1 but grows by only 1d8 a rank.

That makes it a way to fight an enemy he cannot reach for a whole turn, with fire for an enemy weak to it. Laughing Shadow's mobility and Dimensional Assault usually get him into reach instead, so it earns a low slot only when the enemies are expected to stay out of reach.""")

n('Scouring Sand', '003001', 'CDD', """Scouring Sand can be delivered through Expansive Spellstrike, centring the burst on a corner of the target's square, and every creature in it that fails its save is dazzled until it spends an action clearing its eyes. Dazzled gives each attack a one-in-five chance to miss, so against a group it either costs several enemies an action or makes their attacks less reliable for the rest of the fight. The burst is wide enough to catch allies fighting beside the target, and keeping the area in place costs an action each round that he needs for recharging.

Its other use is clearing tangled undergrowth and plant-based spells such as entangle, which matters in forest fighting. It is a modest effect for a rank-1 slot, which Sure Strike usually takes.""")

n('Threefold Limb', '322030', 'BDD', """Threefold Limb is an attack spell, so a Spellstrike carries it to the end of Aspera's reach and uses the Strike's roll, and its damage keeps pace with the better attack spells at every rank. Each hit adds a choice of three effects. The water form moves the target up to 10 feet, which can pull an enemy off an ally, into a flank for him, or away from an ally it threatens. The ice form stops an enemy that tries to escape his reach, and the steam form makes the target's attacks less reliable for a round.

None of these effects is as strong as Briny Bolt's blindness, but being able to choose between them, and between three damage types, makes it a flexible attack spell for a low slot. The Reposition needs no check once the spell hits, and as with the Reposition action the target stays within his reach and can't be moved through obstacles.""")

n('Unbroken Panoply', '000001', 'DDD', """Unbroken Panoply can make a broken weapon usable for an hour, which matters only if an ally's weapon is broken in a fight with no time to repair it, and then the weapon only deals nonlethal damage. Its other effect would let Cyrus add a broken weapon's potency bonus to Diplomacy while holding it, but his worn items already give an item bonus to Diplomacy, and only the higher one applies. It is a spell built for an adventure's ceremonies rather than for his needs.""")

n('Allfood', '000001', 'DDD', """Allfood solves hunger when the group has run out of food and has something to spare, such as wood or cloth. Rations, Survival and Create Food cover that need, and it never matters in a fight, so it is not worth a slot or an item.""")

n("Bee-Man's Summons", '000002', 'CCC', """Bee-Man's Summons works best as an agreed signal: if the group splits up, an ally in trouble only has to say Cyrus's full name and he learns where they are. It also tells him when someone nearby is discussing him, which can be useful in a city where he is negotiating. It needs no actions once cast and lasts all day, but it costs a rank-2 slot for something that may never happen, so a scroll or a wand used on mornings when the group expects to separate is the better way to carry it.""")


# ───────────────────────── batch 03: adventure-path entries ─────────────────────────
n('Blast of the Bellows', '030000', 'CCD', """Blast of the Bellows brings flying enemies down to where Cyrus can reach them, which matters to someone who fights with a polearm. A flyer that hovers over the area has to keep passing an Acrobatics check or drop, and the difficult terrain slows it while it tries to leave. There is no save, only the check against his spell DC, and a flyer can simply stay out of the area or leave it on its turn.

Fly lets him go up to the enemy instead, and it keeps working wherever the fight moves. This is worth carrying as a scroll for a fight against flyers over a fixed area, such as a courtyard or a nest, but it does not earn a slot.""")

n('Blood Duplicate', '000001', 'DDD', """Blood Duplicate makes a convincing copy of a key, a document or a tool, but only as long as Cyrus stays beside it, so it cannot be left behind in place of the original or handed to anyone who will touch it. That leaves only brief deceptions, such as showing an object he does not have, and Illusory Object does that with no need to stay close. It is not worth a slot or an item.""")

n('Boneshaker', '302020', 'CDD', """The two-action version of Boneshaker is a Fortitude payload for a Spellstrike, with damage close to the standard for its rank and enfeebled on a failure, which weakens a strong enemy's attacks. It does nothing to creatures without skeletons, such as oozes, elementals and many constructs, and its damage grows only every second rank. The three-action version adds forced movement, but it cannot be delivered through a Spellstrike and takes his whole turn.

Its damage and its enfeebled condition both need a failed save to matter much, and rank-2 slots have stronger Fortitude spells to compete with, so it is rarely the right choice.""")

n('Buzzing Servants', '010001', 'DDD', """Buzzing Servants builds a wall one square at a time, starting with a full turn and continuing with an action every round. That is far too slow for a fight, where it costs the actions Cyrus needs for Spellstrike, and a mundane barricade does as well outside one. It is not worth a slot or an item.""")

n('Carrion Mire', '041000', 'BDD', """Carrion Mire knocks down every creature in its area that fails a Reflex save, and it makes the same demand again at the start of each of their turns for as long as it lasts. A prone enemy is off-guard, which turns on Laughing Shadow's extra damage for him and helps every ally in melee, takes a penalty to its attacks, and has to spend an action to Stand. Standing up within Aspera's reach provokes Reactive Strike from level 6, so an enemy that stays to fight pays for it each round. The mire also blocks vitality healing, which matters against enemies with a healer.

It takes a whole turn to cast and an action each round to keep, which is the action he would use to recharge his Spellstrike, and it affects his allies as well as his enemies. It is best cast on a group before the two sides meet, with allies told to stay clear, and then sustained only for as long as enemies remain in it.""")

n('Horrifying Blood Loss', '004000', 'BDD', """Horrifying Blood Loss costs a single action and frightens its target even on a successful save. Gouging Claw, his usual Spellstrike payload, leaves the target bleeding, so the condition is easy for him to meet: a Spellstrike with Gouging Claw followed by this spell gives damage, bleed and frightened in one turn. After a failed save the target stays at least frightened 1 for as long as the bleed continues, which lowers its AC, attacks and saves against every ally.

From rank 4 it also reaches up to four other enemies who can see the target, which makes it a group debuff for one action. The cost is the action he would usually spend recharging his Spellstrike, and creatures immune to bleed, fear or mental effects are out of its reach, which includes most undead and constructs. Against living enemies it is a strong choice for a rank-2 slot and a better one at rank 4.""")

n('Impeccable Flow', '000200', 'CCD', """Impeccable Flow is a small bonus to everything except attack rolls, and it lasts only a minute. In a fight it costs two actions for +1 to saves, which is a poor exchange for a character whose turns are built around Spellstrike. Out of a fight it can support an important Diplomacy or Recall Knowledge check, but a critical failure turns it into a penalty. A scroll read before a key negotiation is the most it deserves.""")

n("Kgalaserke's Axes", '000300', 'ABB', """The one-action version of Kgalaserke's Axes is a cheap and lasting improvement to every Spellstrike Cyrus makes. Cast on himself at the start of a fight, it gives +1 to his attack rolls for a minute, which is usually the whole fight, for a single action. Every Strike and every attack spell he delivers becomes more likely to hit and to score a critical hit, and it can go on a melee ally instead when that ally needs it more.

It is a status bonus, so it does not add to Heroism or to an ally's Bless or similar spells, and it gives nothing to Trip, which is a skill check. The two-action version is far weaker. A minute is short enough that a scroll or wand has to be used once the fight is certain, which costs actions to draw it and regrip Aspera, so a rank-2 slot is the best place for it.""")

n('Mark of Blood', '000003', 'CCD', """Mark of Blood is a tracking curse delivered through Aspera. It suits a fight against someone the group expects to escape, such as a spy, a cult leader or a messenger who must be followed back to their masters, because one hit leaves a mark that lets Cyrus find them later. The mark itself is also permanent evidence that can identify the creature.

It costs two actions before the fight, or during it, and the tracking needs a failed Will save. Since the need can usually be foreseen, a scroll read before such a fight is the best way to carry it.""")

n('Mental Map', '000002', 'CCC', """Mental Map turns a guide's or a prisoner's memory of a place into a bonus for Cyrus, which helps when the group is about to enter a fortress, a ruin or a city district they know only through someone else. The bonus applies only to Survival and Recall Knowledge, which suits his Intelligence-based skills, but it gives no map or layout as such. It is a spell for preparing an expedition, so a scroll or wand is enough.""")


# ───────────────────────── batch 04: adventure-path entries ─────────────────────────
n('Mind Games', '030000', 'BDD', """Mind Games takes an action from its target on every failed Will save, and it does so without the incapacitation trait, so it works on enemies of a higher level as well. It targets Will, so it can go into a Spellstrike with no extra actions, and the save is rolled even if the Strike misses. After that he can sustain it for a fresh save each round, trading one of his actions for a chance at one of the enemy's.

Sustaining it uses the action he would otherwise spend recharging his Spellstrike, so he will usually let it lapse after the first save unless the target is the most dangerous creature in the fight. A critical success stuns him instead, which makes it a poor choice against an enemy with a strong Will, and creatures immune to mental effects ignore it. It also needs a 3 gp game piece as a focus.""")

n('Osseous Cage', '020000', 'CDD', """Osseous Cage can hold one enemy in place on a failed save, which keeps it from reaching his allies or escaping his reach. The cage is very weak, though: the trapped creature can break it with a single good Strike, or try to Escape against his spell DC, and its area is a cube, so it gains nothing from Expansive Spellstrike. Sustaining it costs the action he needs for recharging. It holds a weak enemy for a round or two at best, which is not enough for a rank-2 slot.""")

n('Rime Slick', '230000', 'CDD', """Rime Slick's value lies in the minute of difficult terrain it leaves over a 15-foot burst, which slows enemies trying to reach his allies or to escape. Its damage is very low for its rank, and the ice slows his allies just as much, along with Cyrus himself, whose plan depends on moving freely to flanking squares. Delivered through Expansive Spellstrike, a burst that size usually includes the square he is standing on. Cast directly at a group that has not reached the party yet, it is a fair control spell, but rank-2 slots have stronger ones.""")

n('Sea Surge', '130020', 'BDD', """Sea Surge works on any solid surface, not just near water, and it can knock prone every creature in a strip up to 15 feet wide and 60 feet long, then keep going for another 60 feet on the next turn. A prone enemy is off-guard to everyone, which turns on Laughing Shadow's extra damage, and has to spend an action to Stand, which provokes Reactive Strike from level 6 if Cyrus is close enough. Targeting Fortitude makes it a good answer to agile skirmishers that would shrug off Grease.

It has no target or burst, so it cannot go into a Spellstrike, and the wave affects allies in its path as well. It is a strong direct-cast control spell for the first round of a fight, when enemies are lined up and his allies are not yet among them.""")

n('Shadow Zombie', '010000', 'DDD', """Shadow Zombie works only on zombies of a very low level, and the zombie it controls cannot attack, so all it does is take one weak enemy out of a fight while costing Cyrus an action each round to command it. Any spell that damages the zombie does more for the same slot. It is not worth a slot or an item.""")

n('Swallow Light', '300000', 'DDD', """Swallow Light needs a magical light to consume, which Cyrus can provide with his own Light cantrip, and then two more actions before the first breath. The breath weapon is not a spell, so it cannot go into a Spellstrike, its damage is low for a cone, and half of it does nothing to undead. Four actions for a weak cone that can be used once every few rounds is a poor trade for a magus, so it is not worth a slot.""")

n("The Queen's Rainbow", '002000', 'DDD', """The Queen's Rainbow takes a whole turn to create a strip of dazzling light that any creature, ally or enemy, can avoid by not standing in it. It does nothing as it is cast, and it cannot go into a Spellstrike, since it takes three actions. For a magus whose turns are built around Spellstrike, a full turn for a brief, avoidable penalty is a poor exchange.""")

n('Umbral Mindtheft', '100002', 'DDD', """Umbral Mindtheft depends on a Thievery check to Steal from a creature within reach, takes a random Lore unless the check is a critical success, and its damage depends on how well trained the target is in that Lore. It could pull useful knowledge out of a captive scholar, but the outcome is too uncertain for a rank-2 slot, and it does nothing reliable in a fight.""")

n('Vicious Jealousy', '020000', 'CDD', """Vicious Jealousy is a way to stop an enemy supporting the others, such as a healer, a commander or a caster who buffs its allies, and from rank 4 it can affect a whole group. It does nothing to stop the target fighting Cyrus and his allies, and only a critical failure costs it actions. It can go into a Spellstrike since it targets Will, but sustaining it costs the action he needs for recharging. It is worth a slot only against a group that depends on one supporting member.""")

n('Bone Flense', '000100', 'DDD', """Bone Flense can only be cast on a weapon wielded by a member of the Red Mantis, so it cannot be cast on Aspera. Unless the group includes a member of that order, it has no target at all.""")


# ───────────────────────── batch 05: adventure-path entries ─────────────────────────
n('Bonewall Bulwark', '220200', 'BDD', """Bonewall Bulwark gives Cyrus a free attack at the start of every turn for a minute, with no action and no need to sustain it, so its damage adds up over a whole fight. Placed beside the spot where he means to hold, it also gives him cover from enemies on the other side and narrows the ways they can reach him or his allies. Two actions in the first round buy several rounds of extra damage, which suits the turns when he casts instead of striking.

The attacks use his spell attack modifier, which is lower than Aspera's, and they only reach creatures within 5 feet of the wall, so a mobile enemy can stay clear of it. The wall is easily destroyed if the enemy decides to break it. It is a good choice in a fight he expects to hold in one place, such as a corridor or a doorway, and less useful in an open one.""")

n("Caster's Imposition", '000001', 'DCD', """Caster's Imposition does nothing in an ordinary fight, and it takes a whole turn. Its use is stopping a ritual or a coven: removing one participant can make a ritual impossible to perform or strip a hag coven of its shared spells. That situation is rare and usually known in advance, so a scroll carried for it is the most the spell deserves.""")

n('Conjured Conveyance', '000002', 'CCC', """Conjured Conveyance moves the group faster than walking for an hour or two, and Cyrus can pilot it himself with Arcana, one of his best skills. It cannot carry the whole group with its pilot, it lasts only a few hours even when heightened, and it does nothing in a fight. A scroll or wand is enough for the days when the group has to cover ground quickly.""")

n('Deep Sight', '000003', 'DDD', """Deep Sight does something Cyrus needs, since as a human he cannot see in darkness. Darkvision does the same from a rank-2 slot, can be cast on an ally from rank 3 and lasts all day from rank 5, while Deep Sight works only on him and needs rank 7 to last the day. There is no reason to carry it in place of Darkvision.""")

n('Excise Lexicon', '000001', 'DDD', """Excise Lexicon could stop a guard understanding the word for intruder or a witness repeating a particular word, but it cannot remove a name and needs a failed Will save. Uses like that are rare and depend on the GM's view of what a missing word prevents, and the spell does nothing in a fight. It is not worth a slot or an item.""")

n('Gasping Marsh', '303000', 'CDD', """Gasping Marsh can be centred on his target's square through Expansive Spellstrike, and each creature in it takes moderate poison damage at the start of its turn and may be sickened. Sustaining it lets him move the gas onto another group each round, but every action spent that way is one he needs for recharging. Many of the enemies most likely to be fought in groups, such as undead and constructs, are immune to poison or do not breathe, and the damage arrives only when each creature's turn begins. Rank-3 slots have more dependable area spells.""")

n("Ibex's Harvest", '000200', 'CDD', """Ibex's Harvest is a quick way to shield himself or an ally for a fight, with temporary Hit Points that cost only one action. The amount is modest for a rank-3 slot, temporary Hit Points do not add together, and False Vitality already gives Cyrus as many for a whole day from a lower slot. Its real use is protecting an ally who is about to take a beating, which is worth an action but rarely a slot.""")

n('Lashing Rope', '200000', 'DDD', """Lashing Rope gives Cyrus a weapon with reach and the trip trait that attacks with his spell attack modifier, and that is something he already has in Aspera, which attacks with a better modifier and deals more damage with its runes. Each Strike with the rope also counts toward his multiple attack penalty, so it adds nothing to a turn that Aspera would not do better. It is not worth a slot.""")

n('Overwhelming Memory', '024000', 'BDD', """Overwhelming Memory has an effect on any result but a critical success, and it can go into a Spellstrike because it targets Will. The choice of memory lets him fit the effect to the turn: the terrifying memory frightens an enemy as Fear does, and the gleeful memory stops it using reactions, so his allies can move past it or cast beside it without provoking. On a failed save the target is also stupefied for as long as he sustains the spell, which cuts into an enemy caster's spell DC and makes its spells fail some of the time.

The memory itself lasts only a round, and keeping the stupefied condition going costs the action he needs for recharging. Creatures immune to mental or emotion effects ignore it. It is a good single-target debuff against a spellcaster, though heightened Fear reaches more enemies from the same slot.""")

n('Pyrotechnics', '004001', 'CCD', """Pyrotechnics can blind every creature in a large area on a failed Fortitude save, and even a success dazzles them, which is a strong effect for a rank-3 slot. It needs a fire to work from, such as a brazier, a campfire, a torch or a creature made of fire, and the burst centres on that fire, so its placement depends on the room more than on where the enemies stand. It affects allies in the area as well, and it cannot go into a Spellstrike because it targets a fire.

In a fight around fires or torches it can decide the opening round, and elsewhere it cannot be cast at all. That makes it a spell to carry as a scroll for places where fire is known to be present, rather than one to prepare.""")


# ───────────────────────── batch 06: adventure-path entries ─────────────────────────
n('Thief of Fortune', '000201', 'CDD', """Thief of Fortune copies a buff, either from an enemy that has protected or strengthened itself, or from an ally whose spell Cyrus would also like to have. Copying an ally's Haste or Heroism gives him the same benefit for the cost of halving its duration for both of them, which is usually still enough for one fight. It needs a successful counteract check and a buff worth copying, and it costs two actions and a rank-3 slot for something that the original caster could often have cast on him directly. It is a clever option rather than a regular one.""")

n('Transcribe Conflict', '000101', 'DDD', """Transcribe Conflict pays off only when the group fights the same kind of creature again within the hour, and then it gives +1 to Cyrus's initiative, which already benefits from Incredible Initiative. The written account and the Recall Knowledge check have some value after a fight against an unfamiliar foe, but Magus's Analysis and his Lores already serve that purpose. It is not worth a slot or an item.""")

n('Unseasonable Squall', '130020', 'BDD', """Unseasonable Squall can knock down a whole group of Medium or smaller enemies at once on failed Fortitude saves, and it brings fliers crashing down. A prone enemy is off-guard to everyone, which turns on Laughing Shadow's extra damage, and must spend an action to Stand, which provokes Reactive Strike from level 6 if it is within his reach. Targeting Fortitude makes it reliable against nimble skirmishers.

The burst is too large for Expansive Spellstrike without catching himself and his allies, so it belongs in the first round, cast at a group before the two sides meet. Large creatures are not affected at all, so it is a spell for groups of human-sized enemies rather than for monsters.""")

n('Wall of Radiance', '112000', 'DDD', """Wall of Radiance does not stop anyone crossing it, so for a whole turn of actions it gives only minor damage to those who walk through and dazzled to creatures standing beside it, which can include his allies and himself. A wall that blocks movement or sight is worth a turn in some fights, and this one does neither until rank 4. It is not worth a slot for someone whose turns are built around Spellstrike.""")

n('Bridge of Vines', '010003', 'CBC', """Bridge of Vines gets the whole group across a chasm, up a cliff or over a swamp at once, and it turns against any enemy that tries to follow. It is a dependable answer to an obstacle and does nothing else, and a turn spent creating it in a fight is rarely worth it. A scroll carried for difficult ground is the best way to have it, since the need is easy to see coming.""")

n('Call the Blood', '200000', 'DDD', """Call the Blood deals below-average damage for its rank, does nothing to undead or constructs, and leaves Cyrus sickened 2 whenever it works, which lowers his attacks, AC and saves until he spends actions to recover. The benefits it grants are for undead casters only. It is a poor spell for him at any rank.""")

n('Clownish Curse', '002000', 'DDD', """Clownish Curse hampers the skills of a sneaking or tumbling enemy, such as an assassin, a thief or a creature that would use Acrobatics to Escape a grab. Those checks are rarely what decides a fight, and on a successful save it lasts only a round. It is too narrow for a rank-4 slot.""")

n("Daydreamer's Curse", '002001', 'CDD', """Daydreamer's Curse can go into a Spellstrike, since it targets Will, and even a successful save leaves the target worse at Perception for ten minutes, which helps allies hide from it or deceive it. On a failure the curse is permanent, which makes it more useful as a tool against a guard or a recurring foe than in a fight, where the target's Perception has usually already been rolled for initiative. It is narrow for a rank-4 slot.""")

n('Deathless March', '004000', 'CDD', """Deathless March is a fear effect that reaches every living creature within 20 feet of Cyrus and frightens them even on a successful save, which makes it a strong debuff when he is surrounded. It does not distinguish between enemies and allies, so it is only safe when his allies are further away, such as after he has teleported into the middle of a group with Dimensional Assault. Any undead enemies nearby are quickened instead, and creatures immune to fear or mental effects ignore it. It is worth a slot only for a fight where he expects to stand among living enemies on his own.""")

n('Favorable Review', '000002', 'DCD', """Favorable Review can silence a critic or a hostile witness, which might matter in a scene of courtly intrigue where Cyrus is negotiating. It needs a touch and a failed save against the incapacitation trait, and a target that succeeds is unaffected, though it believes the spell was harmless. Such a moment is planned in advance and rare, so it is worth a scroll at most.""")


# ───────────────────────── batch 07: adventure-path entries ─────────────────────────
n('Forgotten Lines', '000002', 'CCD', """Forgotten Lines recovers what has been censored, cut out or burned from a document, which can open a line of investigation that nothing else would. Cyrus is the group's scholar, so the occasions when it matters will usually fall to him. They are rare and come with time to prepare, so a scroll read when such a text turns up is the right way to use it.""")

n('Mutilate', '300000', 'CDD', """Mutilate is a plain Fortitude payload for a Spellstrike, with slashing damage close to the standard at rank 4 and a little bleed on a critical failure. The cost to Cyrus is a trivial 1d4 damage. Its damage grows by only 1d8 a rank, so it falls behind from higher slots, and it has no further effect to set it apart from the other Fortitude spells at its rank. It is a serviceable choice when no stronger Fortitude spell is available.""")

n('Necrotic Radiation', '100001', 'DDD', """Necrotic Radiation turns an object or a small area into a slow hazard. The damage is very low for a rank-4 slot, it does nothing to undead or constructs, and anyone who notices it can simply put the object down or step out of the square. It has no use in a fight and only a sinister one outside it.""")

n('Procyal Philosophy', '000300', 'BCD', """Procyal Philosophy gives one creature an extra Aid every round for a minute without costing anyone a reaction. The procyal's bonus is his spell DC minus 10, so from level 9 its Aid fails only on a natural 1 and critically succeeds more often than not, giving the target +1 or +2 to one attack roll or check each round. Cast on himself, that means a better chance to hit and to score a critical hit with each Spellstrike, and because it is a circumstance bonus it adds to status bonuses such as Heroism or Kgalaserke's Axes.

It costs two actions, which is a whole turn's worth with a Stride, and the bonus applies to only one roll each round. Out of a fight, the same bonus helps an ally through a difficult skill check. It is a good use of a rank-4 slot in a long fight against a single strong enemy.""")

n("Ranage's Circle", '034000', 'BDD', """Ranage's Circle is a strong single-target payload for a Spellstrike, because it targets Fortitude and has an effect even on a successful save. On a failure the enemy is held in place within Aspera's reach and its AC and Reflex are lowered by 2 until it breaks free and moves, which makes it easier to hit and easier to Trip. The difficult terrain around it slows allies who want to stand beside it, but Cyrus attacks from two squares away and is not affected.

It has the linguistic trait, so it works only on a creature that understands the language he speaks, which leaves out animals, mindless creatures and many monsters. Against intelligent enemies it is one of the better control spells at rank 4.""")

n("Sage's Curse", '002000', 'DDD', """Sage's Curse muddles an enemy's knowledge, which almost never matters in a fight and only occasionally outside one, such as against a rival scholar or an enemy who must identify something. A rank-4 slot is too much for that.""")

n('Steal Voice', '030001', 'BCD', """Steal Voice is a strong answer to an enemy spellcaster. In the remaster rules, being unable to speak prevents spellcasting for most casters, so even on a successful save the target loses its spells until the end of its next turn, and on a failure for a minute. It targets Fortitude, which is usually a caster's weakest save, and it can go into a Spellstrike. The ability to speak in the target's voice also gives it uses in deception.

It has the incapacitation trait, so an enemy of more than twice the spell's rank treats its save as one step better, which makes it far weaker against a powerful caster unless it is cast from a high slot.""")

n('Stonesense', '000001', 'DDD', """Stonesense tells Cyrus where creatures are moving through natural stone, which helps in caves and nowhere else. It costs a whole turn and an action every round, and it says nothing about creatures on worked stone, wood or earth. It is too narrow for a rank-4 slot.""")

n('Swarming Wasp Stings', '302000', 'CDD', """Swarming Wasp Stings works through Expansive Spellstrike, and the venom keeps hurting and making enemies clumsy for several rounds after a failed save, which lowers their AC for the whole group. Its first round of damage is small, much of the rest depends on further failed saves, and poison immunity is common among undead, constructs and elementals. It is a modest area spell for a rank-4 slot.""")

n('Vision of Beauty', '021000', 'CDD', """Vision of Beauty can make an enemy walk where Cyrus wants it, such as out of a doorway, away from an ally or past him so that it provokes Reactive Strike, and leave it fascinated afterwards. It can go into a Spellstrike, since it targets Will. The movement lasts only a round, fascination ends when anyone acts against the target, and the incapacitation trait makes its stronger results unlikely against an enemy of more than twice its rank. It is a narrow use of a rank-4 slot.""")


# ───────────────────────── batch 08: adventure-path entries ─────────────────────────
n('Ancestral Winds', '415000', 'BDD', """Ancestral Winds frightens every living creature in a large area even on a successful save, which lowers the AC, attacks and saves of a whole group for every ally, and those that fail are frightened 2. The damage is modest for its rank, but it comes on top of the fear. Sustaining it lets him sweep the area onto a second group the next round, at the cost of the action he would use to recharge his Spellstrike.

The burst is far too large for Expansive Spellstrike, so it is cast directly at range, ideally before the two sides meet, and it harms allies who are caught in it. Undead and constructs are immune, as are creatures immune to fear or mental effects. Against a group of living enemies it is a strong opening spell for a rank-5 slot.""")

n('Blind Eye', '000001', 'DCD', """Blind Eye does not protect Cyrus from scrying; it disables a particular object used to scry, so it is a tool for sabotage. If the group gets its hands on an enemy's crystal ball or a diviner's focus for a minute, it stops that object being used against them for the rest of the day. That chance is rare and comes with no warning, so a scroll kept for it is the most the spell deserves.""")

n("Domora's Defense", '000300', 'CDD', """Domora's Defense protects three allies at once, and the guardian's Shield Block works against spells and magical effects as well as weapons, which an ordinary shield cannot do. For Cyrus it also gives a block that needs no hand, since Aspera occupies both. The +1 to AC is a circumstance bonus, so it adds nothing for an ally who already raises a shield, and using the block costs a reaction, which he would sooner keep for Reactive Strike.

The spell ends as soon as he stops sustaining it, so its protection costs him an action every round, the one he needs for recharging his Spellstrike. It is linguistic, so allies who do not understand his language gain nothing. It is a reasonable defensive spell for a hard fight, but the upkeep is a high price.""")

n('Incendiary Fog', '500000', 'DDD', """Incendiary Fog is easy for Cyrus to set off himself, since a Spellstrike with Ignition into an enemy inside the cloud counts as a fire effect. Even so, it takes a full turn to cast and another action to ignite, and in the meantime the cloud conceals both sides. Fireball heightened to rank 5 deals the same damage in the same area for two actions with no setting up. Its only advantage is as a trap laid before enemies arrive carrying flames, which is too rare to justify a slot.""")

n('Infectious Comedy', '030000', 'CDD', """Infectious Comedy can go into a Spellstrike because it targets Will, and even a successful save stops the target using reactions while the spell lasts, which helps allies move around it. A failure leaves it slowed for as long as he keeps the spell going, and each round he can add another target. Every part of that depends on sustaining it with the action he needs for recharging, and the incapacitation trait makes enemies of more than twice its rank much harder to affect. Slow does the main job without sustaining from a lower slot, so this is a narrow choice.""")

n("Lashunta's Life Bubble", '000102', 'CCB', """Lashunta's Life Bubble covers most of an expedition's environmental hazards in one spell: water, airless places, heat and cold, and some protection against poison gas. Each casting protects only one creature, so a whole group needs several. The need is known in advance and lasts for hours, which makes a wand the natural way to carry it, used each morning on the member who most needs it.""")

n('Pillars of Sand', '030032', 'CCD', """Pillars of Sand can lift an enemy 30 feet into the air, where it must climb down or fall, and if Cyrus destroys the pillar when he next sustains the spell, it falls and lands prone. It can also give his allies high ground or cover, or block a corridor. It takes a whole turn to cast and an action for each change, it needs natural ground, and a creature that succeeds at its save simply steps aside. Its uses outside a fight, such as reaching a high ledge, are the more dependable ones, so a scroll is the best way to carry it.""")

n('Return Beacon', '000002', 'CCD', """Return Beacon is a way back from a dungeon or an enemy's house, but at the ranks Cyrus can use it often, it moves only him, takes a minute and works within a mile. That makes it useful for getting a scout out of a place once the work is done, but not for rescuing the group from a fight. It is worth a scroll for a planned solo infiltration.""")

n('Ritual Obstruction', '000001', 'DCD', """Ritual Obstruction stops enemy rituals in a place for a day, which can matter a great deal when the group knows where a ritual will be attempted and cannot be there to interrupt it. It has no other use, so it belongs on a scroll bought for that situation rather than in a slot.""")

n('Sawtooth Terrain', '430000', 'CDD', """Sawtooth Terrain combines damage, bleeding and difficult terrain over a large area, and the Speed penalty lasts until the creature is healed, which can stop enemies reaching his allies for the rest of the fight. It takes a whole turn to cast, so it cannot go into a Spellstrike, and the area is large enough to catch his allies, who would take the same damage and slowing. It suits an opening turn against a group that has not reached the party, but for a magus a whole turn is a high price.""")


# ───────────────────────── batch 09: adventure-path entries ─────────────────────────
n('Wyvern Sting', '300000', 'CDD', """Wyvern Sting can be delivered through a Spellstrike, which carries its touch to the end of Aspera's reach, and it targets Fortitude. Against a creature that keeps failing its saves the venom adds up to heavy damage over a few rounds, but the first round's damage is modest for rank 5, and a creature immune to poison, which includes most undead, constructs and elementals, takes only the small piercing damage. Rank-5 slots have more dependable Fortitude spells.""")

n('Aura of the Unremarkable', '000003', 'CBD', """Aura of the Unremarkable lets the group do something conspicuous in plain view, such as searching an office while a clerk watches, questioning someone in a busy street or slipping past a checkpoint with something they should not have. It suits the infiltration and investigation that Cyrus leads, and creatures that fail may never remember what they saw. It breaks the moment anyone acts with hostility, it needs sustaining, and creatures that succeed see everything, so it supports a plan rather than replacing one. A scroll read for a particular job is the best way to have it.""")

n('Bound in Death', '100200', 'CDD', """Bound in Death halves the damage Cyrus takes from one hit each round while the linked enemy keeps failing its saves, and passes that half to the enemy. For someone who stands at the front, that is a real defence, but a successful save gives no protection for a round, and keeping the link costs the action he needs for recharging. Dealing damage to himself in the hope of passing half of it on is a poor trade. It is a weak use of a rank-6 slot.""")

n('Crimson Breath', '201000', 'CDD', """Crimson Breath can go into a Spellstrike as a Fortitude payload, but its results are uneven. A successful save deals moderate poison damage at once, while a failure deals less in the first round and relies on persistent bleed and the drained condition to do its work over the rest of the fight. The poison's later saves are against his spell DC. Creatures immune to poison avoid both, and many of them are also immune to bleed. Rank-6 slots have stronger Fortitude spells.""")

n('Ravenous Darkness', '220000', 'DDD', """Ravenous Darkness hampers creatures inside it, but it takes a whole turn, its damage is very low for rank 6, and the darkness blinds Cyrus and any ally without darkvision as surely as it blinds the enemy. A spell that makes his own side unable to see is a poor choice for someone who needs to find flanking squares and judge his reach.""")

n('Suffocate', '130000', 'BDD', """Suffocate's damage is low, but a failed save forces the target to hold its breath, and under the suffocation rules a creature that speaks, including to cast a spell, loses all its air at once and falls unconscious, while one that attacks or casts loses two rounds of air each turn. An enemy spellcaster that fails is therefore close to helpless, and a fighter that keeps attacking runs out of air within a few rounds. It targets Fortitude, which is usually a caster's weakest save, and it can go into a Spellstrike.

All of that lasts only while Cyrus sustains the spell, which costs the action he needs for recharging, and the incapacitation trait gives enemies of more than twice its rank a better save. Undead, constructs and other creatures that do not breathe are immune.""")

n('Temporal Ward', '030001', 'CBD', """Temporal Ward turns a doorway into a barrier that costs each enemy its turn on a failed save, which can hold a room against a larger force or stop pursuers after a retreat. Only creatures with expert Perception and Thievery can find and disarm it. It takes a whole turn to set and lasts ten minutes, so it is a spell for a fight that is seen coming or an escape that has been planned, and a scroll carried for that purpose suits it better than a slot.""")

n('Blightburn Blast', '200000', 'DDD', """Blightburn Blast is a cone, so it works with Expansive Spellstrike, but its damage is very low for rank 7 and the disease it inflicts takes days to begin, so it does nothing more during the fight. Creatures immune to poison or disease ignore most of it. It is not worth a slot.""")

n('Chrysopoetic Curse', '025000', 'ACD', """Chrysopoetic Curse is a strong debuff against any enemy that wears armour or clothing and carries a weapon. Even a successful save leaves it encumbered for a minute, which makes it clumsy 1 and takes 10 feet off its Speeds, and a failure makes it clumsy 3, lowering its AC and Reflex by 3 for every ally and making his Trip far easier. It has no incapacitation trait, it targets Will and it can go into a Spellstrike.

It does nothing to a creature that wears and carries nothing, such as most animals, dragons and many other monsters, so it is a spell for days when the enemies are armed and armoured. On those days it is one of the best uses of a rank-7 slot.""")

n('Control Sand', '211000', 'CDD', """Control Sand gives Cyrus several small benefits for the price of an action every round, which is the action he needs for recharging his Spellstrike. The sand shield lets him Shield Block without a hand free, but it costs his reaction. The sandblast's damage is low for rank 7, and the sandstorm harms his allies as much as his enemies. None of its options is strong enough to justify the upkeep.""")


# ───────────────────────── batch 10: adventure-path entries ─────────────────────────
n('Devouring Void', '420000', 'CDD', """Devouring Void deals fair damage over a very large area each round and makes it hard for living creatures to leave. That suits a caster standing well back, not Cyrus: it takes a whole turn to cast, an action every round to keep, and a 30-foot burst will usually include his allies, who are also living. Undead and constructs ignore it entirely. For a magus it costs too many turns of Spellstrike for what it returns.""")

n('Entrancing Eyes', '032000', 'CDD', """Entrancing Eyes can hold several enemies near Cyrus in fascination and, with enough actions, paralyse one of them, and it has no incapacitation trait. It demands a great deal, though: an action every round to keep it and another to focus his gaze, which leaves no room for Spellstrike, and fascination ends as soon as anyone acts against the creature, which his allies will be doing. It also affects allies who end their turns near him. It does not fit a magus who attacks every turn.""")

n('Indolent Haze', '050000', 'ADD', """Indolent Haze is one of the strongest group control spells Cyrus can cast at rank 7. Every creature caught in it falls prone even on a successful save, and one that is still in the haze at the end of its next turn falls asleep on any result short of a critical success, since it is already prone. A creature that fails cannot even Stand on its next turn and can only crawl. Prone enemies are off-guard to every ally and turn on Laughing Shadow's extra damage.

It takes a whole turn, so it suits the opening of a fight against a group that has not yet reached his allies, who would be affected the same way if caught in it. It has the incapacitation trait, so enemies of more than twice its rank treat their saves as one step better, and creatures immune to mental or sleep effects ignore it. Against a group of enemies at or below his own level it can end a fight in a round or two.""")

n('Leng Sting', '101000', 'DDD', """Leng Sting's damage is very low for rank 7, and its strongest effect, confusion, comes only after the venom has advanced through two more failed saves. Creatures immune to poison are almost unaffected, and the venom has the incapacitation trait. A rank-7 slot has far better uses.""")

n("Love's Sacrifice", '000400', 'BDD', """Love's Sacrifice keeps Cyrus standing when a hit would drop him, and it is best cast on an enemy rather than an ally. On anything but a critical success the enemy is pulled beside him and takes half the damage or all of it, while he stays on his feet with at least 1 Hit Point. For a character who fights at the front and draws heavy hits, that is a strong insurance policy.

It needs a rank-7 slot to be held for a moment that may not come, it costs his reaction when it does, and creatures immune to mental or emotion effects ignore it. A scroll would have to be in his hand when the damage lands, which Aspera in both hands does not allow, so it only works from a slot.""")

n('Maze of Locked Doors', '030000', 'BDD', """Maze of Locked Doors removes one enemy from the fight even on a successful save, at least for a round, and on a failure until it breaks or picks its way through two doors, which takes a high-level creature a few rounds. It can go into a Spellstrike since it targets Will, which makes it a way to take one dangerous member of a group out of the fight while the rest are dealt with.

Keeping it going costs an action each round, the one he needs for recharging his Spellstrike, and the incapacitation trait means an enemy of more than twice its rank treats its save as one step better, so it works best against the second most dangerous creature in a fight rather than the leader.""")

n('Recall Legacy', '000102', 'CCC', """Recall Legacy gives Cyrus or an ally an extra ancestry feat for a day, chosen to suit the day's challenge, such as a feat that grants a skill, a sense or a defence. Human ancestry feats are mostly general improvements, so the gain for Cyrus himself is modest, and the spell takes a rank-7 slot to provide it. It is more useful as a wand used each morning than as a prepared spell.""")

n('Restore Ground', '020002', 'DCD', """Restore Ground is a tool for demolition. It can bring down a building, a palisade or a bridge, or destroy objects such as a ritual circle's foci or a pile of barricades, regardless of their Hardness. Its effect on a fight is a single round of very difficult terrain. That is a rare need, so a scroll kept for it is the most it deserves.""")

n('Return to Essence', '000002', 'DDD', """Return to Essence removes a magical lock or trap, but spending a rank-7 slot to regain a rank-3 slot is a loss, and Dispel Magic removes the same ward from a much lower slot. The trade only makes sense from a scroll, and even then a Dispel Magic scroll does the main job for less. It is not worth carrying.""")

n('Deluge', '030040', 'CCD', """Deluge brings every flier in a huge area down toward the ground and scatters creatures on the ground away from its centre, which can break up a group or bring fliers within Aspera's reach. It deals no damage to creatures that are not flying, and its push affects allies as well. Against a flying enemy force it is valuable, and otherwise its effect is crude for a rank-8 slot, so a scroll for a fight against fliers is the best way to have it.""")


# ───────────────────────── batch 11: adventure-path entries ─────────────────────────
n('Mimic Spell', '000002', 'CDD', """Mimic Spell turns a rank-8 slot into whatever arcane spell an enemy or ally happens to cast nearby, heightened to rank 8. It does not stop the enemy's spell, the copy costs the same actions as the original on his next turn, and it uses his reaction, which he would sooner keep for Reactive Strike. Whether it produces anything worth having depends entirely on what the other side casts, which is too uncertain for a rank-8 slot.""")

n('Prying Survey', '000004', 'CBC', """Prying Survey is a thorough scouting and searching tool for an hour of exploration, finding hidden doors, traps and lurking enemies across a large area while the group moves through a dungeon or a building. It uses Cyrus's own Perception. It costs a rank-8 slot for what is an exploration benefit, so a scroll read at the entrance to an important site is the best way to use it.""")

n('Undermine Reality', '003000', 'BDD', """Undermine Reality weakens everything a creature does, halving its weapon damage and making its spells and abilities easier to resist, and even a successful save does so for a round. It targets Will, so it can go into a Spellstrike, which makes it a strong defensive payload against a brute or a spellcaster of Cyrus's level or below.

The incapacitation trait means that an enemy of more than twice its rank treats its save as one step better, so against the most powerful enemies only a failed save gives the one-round effect. It is a situational choice for a rank-8 slot, best against the strongest of a group of lesser foes.""")

n('Astral Labyrinth', '000003', 'CBD', """Astral Labyrinth is a day-long defence for a camp, a stronghold or a meeting place against teleporting attackers, summoned creatures and mental magic. It suits a night when the group expects to be hunted by powerful casters. It affects his own teleportation too, including Dimensional Assault, until rank 10 exempts him, so it should never cover a place where he means to fight. A scroll used when such a threat is known is the right way to carry it.""")

n('Call Fluxwraith', '044000', 'BDD', """Call Fluxwraith affects only enemies, which is rare for an effect of this size. Its departure reaches every enemy within 60 feet and leaves those that fail frightened 2 and slowed, which takes an action from each of them for several rounds, and its arrival removes nearby enemies from the fight for a few rounds. It has no incapacitation trait.

It takes a whole turn, so it cannot go into a Spellstrike, and all of its effects need failed Will saves. Against a large group of enemies with weak wills it is a strong use of a rank-9 slot.""")

n('Divinity Leech', '032000', 'CDD', """Divinity Leech is a strong answer to an enemy cleric, champion or other divine caster, since every divine spell it casts risks being lost and heals Cyrus as well. Against any other creature it only fatigues on a failed save. It targets Will, so it can go into a Spellstrike, but keeping it costs the action he needs for recharging. It is worth a slot only for a fight against a known divine caster.""")

n('Linnorm Sting', '301000', 'CDD', """Linnorm Sting can go into a Spellstrike as a Fortitude payload, and its venom deals fire damage, so it can exploit a weakness to fire. Its first round is modest for rank 9, and the venom only adds up if the target keeps failing its saves, while poison immunity stops the affliction altogether. Rank-9 slots have more dependable Fortitude spells.""")

n('Trim the Blight', '100001', 'DDD', """Trim the Blight is built for one region's supernatural corruption, and it harms only creatures that carry that blight. Outside that setting it has no target at all, so it is not worth a slot or an item.""")

n('Upheaval', '140022', 'BCD', """Upheaval can lift any group of enemies 60 feet into the air on pillars of his choosing. Those that fail their save fall the whole way and land prone, and those that succeed are stranded on top until they climb down a sheer pillar, so either result takes them out of the fight for a time. He chooses the squares, so his allies stay on the ground. It can also bring down fortifications.

The difficult terrain covers a huge area, including the ground he and his allies fight on, which hampers the movement Laughing Shadow relies on, and collapsing structures can be dangerous to everyone. Fliers are not troubled by it. It is a powerful spell for a large battle against grounded enemies.""")

n('Approximate', '000001', 'D--', """Approximate counts things, such as coins in a pile, to a rough figure. It answers a question that rarely matters and that looking would usually answer too, so it is not worth one of his cantrip slots.""")


# ───────────────────────── batch 12: remaining entries, rank 0 ─────────────────────────
n('Artistic Recollection', '000002', 'C--', """Artistic Recollection gives Cyrus a likeness to show when asking after someone, such as a suspect he glimpsed, a missing person or a building he needs a guide to find. That is a real help in an investigation, but the picture lasts only a minute and the need comes up only now and then. It is worth a cantrip slot on a day spent tracking someone through a city, and not otherwise.""")

n('Bullhorn', '000001', 'D--', """Bullhorn lets Cyrus address a crowd, a battlefield or a group spread across a wide area. Everyone hears him, including enemies, so it is no use for coordinating a plan, and the bonus to Coerce is small. It is worth a cantrip slot only on a day when he expects to speak to a large gathering.""")

n('Create Earthen Facsimile', '000001', 'D--', """Create Earthen Facsimile makes a crude model that cannot bear any weight or be used as a tool, so its only use is illustration, such as a quick model of a building's layout while planning. A sketch does the same, so it is not worth a cantrip slot.""")

n('Deep Breath', '000101', 'D--', """Deep Breath lets Cyrus hold his breath through a short dive, a cloud of smoke or an inhaled poison. From level 3 the heightened version lets him keep casting while holding his breath, at a cost of 10 minutes of air each time. Water Breathing covers longer trips underwater, and the moments when he must hold his breath are rare, so it seldom earns one of his five cantrip slots.""")

n('Detect Metal', '000001', 'D--', """Detect Metal can reveal a hidden weapon on a guest, a metal trap mechanism or a concealed safe. Detect Magic and ordinary searching find most of what matters, and the spell gives no location beyond the area, so it is not worth a cantrip slot.""")

n('Draw Moisture', '000001', 'D--', """Draw Moisture dries a soaked book, map or garment, which can save a document from ruin. That is a rare need, and it has no use in a fight, so it is not worth a cantrip slot.""")

n("Frost's Touch", '000001', 'D--', """Frost's Touch is granted by the gelid shard, an artifact that is plunged into its bearer's heart, and it has no tradition of its own, so Cyrus can only cast it by taking on that artifact. Its heightened versions could make simple tools from ice, but the spell does not make clear whether those objects work as tools, and the base version says they do not. It is not a cantrip he can realistically learn.""")

n('Glamorize', '000001', 'D--', """Glamorize can polish Cyrus's appearance before a court audience, and the GM may give a small bonus for it, but it does not disguise him and its effect on a negotiation is at the GM's discretion. It is not worth a cantrip slot.""")

n('Illuminate', '000001', 'D--', """Illuminate can light up a dark hall in an instant, which helps a human who cannot see in the dark, provided the room already has lamps or candles. Light does more in most places, since it needs nothing to work with, so Illuminate is not worth a cantrip slot.""")


# ───────────────────────── batch 13: remaining entries, rank 0 to 1 ─────────────────────────
n('Invoke True Name', '003000', 'C--', """Invoke True Name turns one turn into a decisive one against a single named enemy: its saves against his next spell are lower and the spell's damage is increased by a weakness. Through a Spellstrike, the save penalty applies to a save spell and the weakness to its damage. All of it depends on knowing the creature's true name, which happens only with a few important fiends, fey or villains, usually after research. It is worth a cantrip slot only for the fight in which that name is known.""")

n('Musical Accompaniment', '000002', 'C--', """Musical Accompaniment can give Cyrus a status bonus to Diplomacy for the length of a conversation, which adds to the item bonuses he already has. Whether it applies to Diplomacy at all is the GM's decision, and music that obviously plays to manipulate a listener may count against him with a suspicious noble. It is worth a cantrip slot on a day built around a negotiation if the GM allows the bonus.""")

n('Protect Companion', '000100', 'D--', """Protect Companion works on a familiar, which has the minion trait, so it becomes usable when the Witch Dedication gives Cyrus one at level 9. Even then it spends his action and reaction to protect a creature that should stay out of harm's way, and a reaction spent this way is one he cannot use for Reactive Strike. It is not worth a cantrip slot.""")

n('Root Reading', '000002', 'D--', """Root Reading can reveal hidden creatures and recent passers-by in woodland, which helps against an ambush or when picking up a trail. It needs plants with roots, so it does nothing in a city or a dungeon, and the ally who scouts and tracks usually has better means of doing both. It is too narrow for one of his five cantrip slots.""")

n('Sigil', '000001', 'D--', """Sigil marks property, a door or a person so that Cyrus can recognise it again. Chalk, paint or a note does the same in most cases, and the invisible mark is the only part that magic adds. It is not worth a cantrip slot.""")

n('Summon Instrument', '000001', 'D--', """Summon Instrument provides an instrument for a performance, which matters only to a character who performs, and Cyrus does not. It is not worth a cantrip slot.""")

n('Take Root', '000100', 'D--', """Take Root protects against being shoved, tripped or disarmed for a single round, by a bonus of only 1. That might matter at the edge of a cliff or against an enemy known to disarm, but an action every round for such a small bonus is too much for someone who needs his actions for Spellstrike. It is not worth one of his five cantrip slots.""")

n('Tremor Signs', '000001', 'D--', """Tremor Signs is a silent, subtle signal that reaches an ally through walls and floors, which can coordinate an infiltration once signals have been agreed. It carries only those prearranged meanings, and creatures with tremorsense can feel it. Message carries actual words to anyone he can see and is the better cantrip for coordination.""")

n('500 Toads', '010002', 'CBD', """500 Toads is a cheap way to set off the traps in a corridor or room before anyone walks into it, which is exactly what a group needs in a trapped dungeon when no one has found the trigger. It does nothing for traps that need a hand to trigger, and in a fight its round of difficult terrain affects both sides. A low-rank scroll or two carried into a dungeon known for traps is the best way to use it.""")

n('Air Bubble', '000102', 'CDD', """Air Bubble saves a creature that is suddenly plunged underwater or into a cloud of airless or poisonous gas, without anyone losing a turn. Planned trips underwater are better served by Water Breathing, so its value lies in surprises, such as a collapsing bridge or a trap that floods a room. It takes his reaction and a rank-1 slot, and a scroll would need to be in his hand when the moment comes, which Aspera in both hands does not allow.""")


# ───────────────────────── batch 14: remaining entries, rank 1 ─────────────────────────
n('Animate Rope', '010002', 'DCD', """Animate Rope can send a rope crawling up a wall and tie it around something at the top, which gets a group up a cliff without anyone climbing first, or untie a captive from a distance. In a fight, binding a creature only reduces its Speed and a standard rope is easily broken, and each command costs an action. Its uses outside a fight are real but occasional, so a scroll is the most it deserves.""")

n('Bone Shield', '000200', 'DDD', """Bone Shield needs a free hand, and Aspera occupies both of his. Letting go of Aspera to hold the shield would leave him unable to Strike until he spent an action regripping, so the spell works against everything his fighting relies on. The Shield cantrip gives a smaller bonus with no hand needed.""")

n('Breadcrumbs', '000001', 'DDD', """Breadcrumbs keeps a group from getting lost in a maze, a cave system or a featureless wilderness, and shows where a scout went so the others can follow. Chalk marks and Survival handle most of those needs, and the trail is as visible to enemies as to allies, so it is not worth a slot or an item.""")

n('Buoyant Bubbles', '000101', 'DDD', """Buoyant Bubbles saves someone who is drowning, such as an armoured ally who has fallen into deep water, and can keep an enemy from diving out of reach. It matters only in or near water, and a rope or Water Breathing handles most of those situations, so it is not worth a slot.""")

n('Camel Spit', '202000', 'CDD', """Camel Spit's first spit is part of the casting, so it can go into a Spellstrike, using Aspera's attack roll and dazzling the target on a hit. The later spits each cost an action and use his spell attack modifier. The damage is very low, and a dazzled enemy misses only one attack in five, while Briny Bolt blinds on a hit for the same slot. It is a weak choice for a rank-1 slot.""")

n('Cinder Scribe', '000001', 'DDD', """Cinder Scribe hides a message on an object, such as a sword or a plate, where only someone who knows to put it in a fire will read it. That suits a long-running intrigue, but ordinary codes and invisible ink serve the same purpose, so it is not worth a slot or an item.""")

n('Cradle Aloft', '000001', 'DDD', """Cradle Aloft could let Cyrus let go of Aspera to use a scroll or a potion and take it back without spending an action. Casting the spell costs the action that the free retrieval saves, so it gains him nothing on that turn, and while Aspera floats any enemy beside him can try to take it. It is not worth a slot.""")

n('Create Water', '000001', 'DDD', """Create Water keeps a group supplied on a journey through dry country. Waterskins and Survival usually cover that need, and it does nothing else, so it is not worth a slot or an item.""")

n('Dome of Tranquility', '000003', 'CBC', """Dome of Tranquility keeps a conversation private from listeners outside it, which suits the negotiations and planning that Cyrus leads. It can also hide the noise of a short fight from guards in the next room, as long as no one walks in or out. Its uses are planned in advance, so a scroll or wand serves better than a slot.""")

n('Equal Footing', '022000', 'CDD', """Equal Footing has a useful effect even on a successful save, since clumsy lowers AC and the Reflex DC that his Trip targets, and it can go into a Spellstrike. It only works on a creature faster than Cyrus, though, and in Arcane Cascade Laughing Shadow makes him faster than most enemies. Against a swift skirmisher or a mounted foe it is a good choice, and against anything else it has no target.""")


# ───────────────────────── batch 15: remaining entries, rank 1 ─────────────────────────
n('Fashionista', '000001', 'DDD', """Fashionista can dress Cyrus or an ally for a ball or a court audience at a moment's notice, which might matter when the group arrives in travelling clothes. It does not disguise anyone, and its bonus applies to a single narrow use of Deception. Ordinary good clothes do the same job, so it is not worth a slot or an item.""")

n('Fishing Spot', '000001', 'DDD', """Fishing Spot takes forty minutes of fishing and cooking to give one creature a bonus that the dice choose, which may or may not be relevant to the hour that follows. It feeds only one creature and the bonus rarely matches the task at hand, so it is not worth a slot or an item.""")

n('Flashy Disappearance', '000020', 'CDD', """Flashy Disappearance lets Cyrus move without being seen, so enemies cannot easily make reactions against him as he leaves, and he may end hidden. Laughing Shadow's speed and Dimensional Assault already give him ways to reposition, and from level 10 Dimensional Disappearance makes each teleport end with him invisible, which does the same job better. It is a rank-1 escape that he rarely needs.""")

n('Fold Metal', '000003', 'CBC', """Fold Metal is a way to smuggle arms and armour past a search. A sword, a shield or a suit of metal armour becomes an egg-sized ball that can be carried in a pocket and restored on the far side, and a magic item keeps its aura but cannot be worn or activated while folded. That fits the infiltrations Cyrus plans, where the group has to arrive unarmed and fight soon after.

The ball does not hide its magic from detection, and an alert guard may notice something odd about it. The need comes with a plan, so a scroll or a wand is the best way to have it.""")

n('Forge', '500001', 'ADD', """Forge is one of the best Fortitude payloads Cyrus can put into a Spellstrike at low level. It deals 3d6 fire damage at rank 1 and adds 2d6 every rank after, so it stays above the usual damage for its rank, and as a save spell it still works when the Strike misses. Fire also exploits the commonest weakness among undead, trolls and plant creatures.

It can also soften a metal door, chain or lock so that his Strikes break through it, and against metal creatures a critical failure leaves them weak to his own physical damage. It deserves a low slot whenever Fortitude is the target's weaker defence.""")

n('Gloom Mantle', '000200', 'CDD', """Gloom Mantle makes attacks against Cyrus miss one time in five, which helps a front-line fighter, but it costs an action every round, the action he needs for recharging his Spellstrike. It also fails in bright light. Blur gives the same concealment for a minute without sustaining from a rank-2 slot, and becomes a studious spell at level 7, so Gloom Mantle only fills the gap before he has rank-2 slots.""")

n('Groom Companion', '000001', 'DDD', """Groom Companion works on a familiar, which Cyrus gains from the Witch Dedication at level 9, but its only effect is a tidy appearance and perhaps entry to a fine establishment. Familiars are small enough to be carried in most places anyway, so it is not worth a slot.""")

n('Hippocampus Retreat', '200020', 'DDD', """Hippocampus Retreat works only when Cyrus is underwater, where he rarely fights. In that situation it combines a modest attack with a safe retreat, but the occasions are too rare to justify a slot.""")

n('Instant Pottery', '000001', 'DDD', """Instant Pottery makes plain clay bowls, jars and similar objects with no moving parts, which a traveller rarely needs and can usually buy. It has no use in a fight, so it is not worth a slot or an item.""")

n('Invisible Item', '000002', 'CBC', """Invisible Item hides an object from sight, which can get a weapon, a stolen document or a key past a casual search, or hide a valuable in a room. A search can still find it by touch, and it does not hide magical auras. Because the need is part of a plan, a scroll serves better than a slot, and a rank-3 scroll keeps the object hidden for a whole day.""")


# ───────────────────────── batch 16: remaining entries, rank 1 ─────────────────────────
n('Item Facade', '000002', 'CCC', """Item Facade can make a valuable object look worthless, so that Aspera or a stolen relic draws no interest from a thief or a guard, or make a damaged object look sound for a deception. Anyone who handles the object can see through it, and it does not hide magical auras. It is a small aid to an infiltration that a scroll covers when the plan needs it.""")

n('Lock', '000002', 'CCC', """Lock secures a door behind the group, which can slow pursuers or keep a camp's room safe overnight, and its DC rises with his spell DC, so it stays hard to force. A barred door or a wedge does much the same where one is available, and the need is rarely urgent, so a scroll or wand is enough.""")

n('Message Rune', '000001', 'CCD', """Message Rune leaves a long, private message for an ally or a contact that only the intended listener can hear, which suits a group that splits up or works through intermediaries. The rune itself is visible, so it marks the spot for anyone watching, and Embed Message covers most of the same needs. A scroll is enough for the occasions it is wanted.""")

n('Metal Merged', '000100', 'DDD', """Metal Merged protects Aspera from being disarmed or dropped, which would matter against an enemy known to disarm. That is too narrow a threat to prepare for, and his relic is unlikely to leave his hands otherwise, so it is not worth a slot.""")

n("Necromancer's Generosity", '000100', 'DDD', """Necromancer's Generosity heals only an undead minion, and Cyrus does not control any undead. It has no use for him.""")

n('Negate Aroma', '000002', 'CCD', """Negate Aroma lets Cyrus or an ally slip past guard dogs, wolves and other creatures that rely on scent, which matters in some infiltrations and in escaping a pursuit by trackers. At rank 1 it covers only one creature, and the need is narrow and planned in advance, so a scroll is the most it deserves.""")

n('Nudge the Odds', '000001', 'DDD', """Nudge the Odds helps only at a gambling table, and it marks Cyrus visibly as someone using magic to cheat. Winning a game might occasionally open a social door, but the risk of being caught outweighs a small bonus to a skill he does not have, so it is not worth a slot.""")

n('Overselling Flourish', '002000', 'CDD', """Overselling Flourish punishes an enemy that has just hit Cyrus, making the rest of its attacks that turn less likely to land and, on a failure, leaving it off-guard to allies who act before him. Both effects end when his turn begins, so they do nothing for his own Spellstrike. It uses the reaction he keeps for Reactive Strike, and a scroll would have to be in his hand, which Aspera does not allow. It is a minor option for a spare low slot.""")

n('Pet Cache', '000001', 'DDC', """Pet Cache keeps the familiar that the Witch Dedication gives Cyrus at level 9 safe from area spells and from enemies who target it, and lets him take it into places where an animal would be unwelcome. A familiar can usually be kept out of harm's way without it, so it is worth having only as a wand used on dangerous days.""")

n('Pyroclastic Truth', '600000', 'DDD', """Pyroclastic Truth is an impossible spell, which a creature can cast only once in its life, with a rare and costly component and a lasting curse on its caster. Its blast covers an area so large that it would burn his allies and any buildings along with his enemies, and the curse is dangerous for someone who fights at the front. It has no sensible place in his spellbook.""")


# ───────────────────────── batch 17: remaining entries, rank 1 ─────────────────────────
n('Quick Sort', '000001', 'DDD', """Quick Sort puts a scattered archive or a spilled pile of papers in order in a minute, which could save time in an investigation of a ransacked study. It is a convenience for a rare situation and does nothing in a fight, so it is not worth a slot or an item.""")

n("Rainbow's End", '200020', 'DDD', """Rainbow's End requires a Mythic Point to cast, which only a mythic character has, and Cyrus is not one. Even with mythic power its damage is trivial, and its value lies in carrying allies across the battlefield, which costs them an action each. It has no place in his spellbook.""")

n('Restyle', '000001', 'DDD', """Restyle changes how clothes look and nothing else. It might help a disguise a little, but Illusory Disguise covers that need far better, so it is not worth a slot.""")

n('Rude Awakening', '000300', 'CCD', """Rude Awakening rescues an ally who has been frightened, stupefied or caught by an emotion effect such as a compulsion to flee, and then protects them for the rest of the fight. That is good support against an enemy that relies on fear or charm magic, but it costs two of Cyrus's actions, it cannot target himself, and its save bonus does not add to other status bonuses such as Heroism. It earns a low slot only against such an enemy, and a scroll covers the occasional emergency.""")

n('Runic Body', '000200', 'DDD', """Runic Body improves only unarmed attacks, and Cyrus fights with Aspera, which carries its own runes. It would help only an ally who fights unarmed and has no handwraps of mighty blows, so it is not worth a slot.""")

n('Seashell of Stolen Sound', '000002', 'CCD', """Seashell of Stolen Sound records a minute of conversation exactly as it was spoken, which gives Cyrus evidence to present later, such as a confession, a plot overheard between two diplomats or an order given by a disguised impostor. That suits his work as the group's investigator and negotiator, though how much a recording proves is up to the people who hear it. It does not reproduce magical sound effects. A scroll held ready during a planned meeting covers most uses.""")

n('Share Lore', '000002', 'CCC', """Share Lore lends Cyrus's specialist knowledge, such as Undead Lore or Warfare Lore, to allies who need to Recall Knowledge or Aid him with it. Since he usually makes those checks himself, it matters mainly when the group splits up or when several people must identify something at once. A scroll or wand covers that occasional need.""")

n('Shell Game', '000001', 'DCD', """Shell Game is a tool for a heist: it can swap a valuable in a closed box or drawer for a fake without anyone touching the box. It needs the objects to be out of sight, which takes some planning, and it has no other use. A scroll for a planned theft is the most it deserves.""")

n('Shielded Arm', '000200', 'DDD', """Shielded Arm gives a shield's protection without holding one, but the arm still has to be raised with an action, and Aspera takes both of Cyrus's hands, so whether he can raise an arm that is gripping a polearm is doubtful. Shield Block also costs the reaction he keeps for Reactive Strike, and the Shield cantrip gives a similar block with no such question. It is not worth a slot.""")

n('Signal Skyrocket', '000001', 'DDD', """Signal Skyrocket calls for help or marks a position across great distances, which can matter when the group is split or waiting for reinforcements. Everyone sees it, including enemies, and an ordinary flare or Sending covers most such needs. It is not worth a slot.""")


# ───────────────────────── batch 18: remaining entries, rank 1 ─────────────────────────
n('Stick On', '020000', 'DDD', """Stick On needs a free hand, which means letting go of Aspera and leaving him unable to Strike with it while the spell lasts. Gluing himself to a creature also hampers his own movement as much as it hampers the target's, which undoes the mobility Laughing Shadow gives him. It works against everything his fighting relies on.""")

n('Summon Construct', '100100', 'DDD', """Summon Construct takes a whole turn to cast and an action every round to keep the construct acting, which is the action Cyrus needs for recharging his Spellstrike. The construct it brings is well below the level of the enemies he faces at every rank, so it rarely does enough to repay that cost.""")

n('Summon Undead', '100100', 'DDD', """Summon Undead has the same problem as every summoning spell for Cyrus: a whole turn to cast and an action each round to direct the minion, which he needs for recharging his Spellstrike. The creature is well below the level of his enemies at every rank, so it adds little to a fight.""")

n('Synchronize', '000001', 'DDD', """Synchronize gives a group a silent, exact signal to act at the same moment, such as for a coordinated raid from several directions. That kind of plan is rare, and Message or an agreed time on a good clock serves most groups well enough, so it is not worth a slot.""")

n('Synchronize Steps', '000020', 'CDD', """Synchronize Steps lets Cyrus and a melee ally move together, so a Stride of his can bring the ally along to keep a flank, or the ally's movement can carry him into position. It uses both creatures' reactions, which Cyrus wants for Reactive Strike, and an action each round to keep it. The positioning it gives is rarely worth that cost.""")

n('Temporary Tool', '000001', 'DDD', """Temporary Tool produces something the group could have carried, and only for a single use. A well-packed kit covers the same need, so it is not worth a slot or an item.""")

n('Thicket of Knives', '001000', 'DDD', """Thicket of Knives makes Feint usable for Cyrus, which can leave an enemy off-guard to his next melee attack and turn on Laughing Shadow's extra damage. A Feint costs the action he would otherwise use to recharge his Spellstrike each turn, and Improvise Strategy gives him off-guard without a Deception check from level 7, so the spell adds little to his turns.""")

n('True Strike', '000600', 'SCC', """True Strike is an excellent spell that does what Sure Strike does (see Sure Strike), whether it is used exactly as written or with the errata's 10-minute immunity.""")

n('Weaken Earth', '003001', 'CCD', """Weaken Earth has two uses. Against a creature of earth or stone, such as an earth elemental, it adds 3 to every physical hit the group lands for a minute, and it can go into a Spellstrike as a Fortitude payload. Against a stone wall, a door or a barricade, it lowers the Hardness enough for Aspera to break through quickly. Both uses depend on the material, so it is a spell for a known enemy or obstacle rather than for daily preparation.""")

n('Weave Wood', '000001', 'DDD', """Weave Wood makes simple woven goods from plant material, which a traveller rarely needs and can usually buy or make by hand. It has no use in a fight, so it is not worth a slot or an item.""")


# ───────────────────────── batch 19: remaining entries, rank 1 to 2 ─────────────────────────
n('Wooden Fists', '000100', 'DDD', """Wooden Fists improves unarmed attacks, and Cyrus fights with Aspera, which already has reach and better runes. Using his fists would mean letting go of his weapon and losing Spellstrike's best delivery, so the spell has no place in his fighting.""")

n('Banishing Touch', '200030', 'DDD', """Banishing Touch needs mythic proficiency and mythic power, which Cyrus does not have, so he cannot cast it as written. Without that, its attack would use a proficiency he lacks, and its effect, throwing an enemy out of his reach, is the opposite of what a reach fighter wants.""")

n('Befitting Attire', '000003', 'CBC', """Befitting Attire lets the whole group walk into a ball, a temple or a court audience looking the part while still wearing their armour, which is exactly what a group that negotiates by day and fights by night needs. It does not change faces or hide weapons that are carried rather than worn, and anyone who touches the illusion may see through it. It is a spell for a planned social occasion, so a scroll or wand is the right way to have it.""")

n('Bone Spray', '400000', 'CDD', """Bone Spray is a plain damage cone that works through Expansive Spellstrike, which lets Cyrus aim it away from his allies from beside his target. Its damage is fair at rank 2 but grows by only 1d10 a rank, the bleed means nothing to undead and constructs, and the cone is short enough to reach only two or three enemies. It adds nothing beyond damage, so other rank-2 area spells usually serve better.""")

n('Brine Dragon Bile', '300000', 'CDD', """Brine Dragon Bile triggers on Aspera's own slashing Strikes as well as on his allies' attacks, so it adds persistent acid damage after a hit for no actions. It costs his reaction, though, and using it on his own turn leaves him without Reactive Strike until his next one. The attack uses his spell attack modifier, which is lower than Aspera's, and the damage, while fair for the slot, is the kind he can usually deal with his Spellstrike instead. It is a minor option for a spare low slot.""")

n('Burrow Ward', '010000', 'DDD', """Burrow Ward stops burrowing enemies from emerging beside Cyrus, which matters only against enemies that attack from underground. That is too narrow a threat to prepare for, and keeping it costs the action he needs for recharging his Spellstrike.""")

n('Cauterize Wounds', '000100', 'CCD', """Cauterize Wounds ends bleeding on several allies at once, which matters against enemies that deal heavy bleed damage. Bleeding usually ends on its own within a round or two, and healing or First Aid deals with it too, so it is worth a scroll for a fight against such an enemy rather than a slot.""")

n('Clad in Metal', '000201', 'BCD', """Clad in Metal makes Aspera count as cold iron or silver for a whole fight, so that every Strike and every Spellstrike against a demon, devil, fey or lycanthrope triggers its weakness. In a Spellstrike the Strike's and the spell's damage are combined for weaknesses, so the bonus applies once to a large total. That is worth a slot against such enemies, and Needle Darts does not replace it, since it applies the material only to its own damage.

The limit applies to the grade of the precious metal, which rises with the spell's rank, and the grade must be able to hold Aspera's runes. Until level 11 his runes are level 8 or lower, so a rank-2 casting gives low-grade metal that holds them. From level 12, when greater striking arrives, he needs a rank-6 casting for standard grade, and once any rune is above level 15 he needs a rank-9 casting for high grade. The spell therefore costs more of his slots as he levels, but it stays available.""")

n('Cleanse Air', '000002', 'CCD', """Cleanse Air clears smoke, poisonous gas or foul air from an area, which can protect the group in a fire, in a poisoned mine or against an enemy that relies on inhaled poison. Whether it removes the clouds created by spells is less clear, since it attempts no counteract check. It is a spell for a known hazard, so a scroll is the right way to carry it.""")

n('Confetti Cloud', '010200', 'CDD', """Confetti Cloud can conceal Cyrus or an ally for a single action, which makes attacks against them miss one time in five, or cover a group's retreat. The concealment works both ways, so his own Strikes against enemies outside the cloud suffer the same flat check, and it does nothing that Blur does not do better for a lone fighter. It is a narrow use of a rank-2 slot.""")


# ───────────────────────── batch 20: remaining entries, rank 2 ─────────────────────────
n('Continual Flame', '000002', 'DDD', """Continual Flame gives the group a permanent light that cannot be blown out, which is useful to a human who cannot see in the dark. Everlight does the same on a gemstone that is not used up, and the Light cantrip covers daily needs, so it is not worth a slot or an item.""")

n('Create Food', '000001', 'DDD', """Create Food saves the group from carrying rations on a long journey or feeds refugees or prisoners, but rations are cheap and light and Survival can find food in most places. It takes an hour and does nothing else, so it is not worth a slot or an item.""")

n('Dancing Shield', '000300', 'CDD', """Dancing Shield gives Cyrus or an ally a raised shield's bonus to AC with no hands needed, which would suit someone whose hands are both on Aspera, provided he carries a shield for it. The bonus lasts only while he sustains the spell, so it costs the action he needs for recharging his Spellstrike every round, and its stronger version needs a Shield Block reaction he does not have. Cast on a fragile ally who is being attacked, it is a modest defence for the action spent.""")

n('Dismantle', '000002', 'DCD', """Dismantle lets Cyrus carry a small tool or weapon past a search in pieces, such as a crossbow, a lantern or a set of tools. It does not work on magic items or on objects without parts, and at rank 2 it lasts only a minute, so the object has to be reassembled almost at once. It is a minor smuggling aid that a scroll covers when a plan calls for it.""")

n('Electrostatic Glider', '000020', 'CCD', """Electrostatic Glider lets Cyrus step off a height and cross a chasm or descend safely while moving a long way sideways, which Gentle Landing does not allow. It does not let him rise, each glide costs an action, and it is useful only where there is height to start from. A scroll is enough for the occasions it is needed.""")

n('Elemental Zone', '000100', 'DDD', """Elemental Zone adds 2 damage to each slotted spell of the chosen element that Cyrus casts into the area, and only 1 to his cantrips. Over a whole fight that is less damage than the rank-2 slot and two actions would have dealt if spent on a damage spell, so it is not worth preparing.""")

n('Empathic Link', '000001', 'DDD', """Empathic Link lets an ally signal fear, pain or calm to Cyrus across a mile, which can tell him when a separated ally is in trouble. It carries no words or location, and Tracing Bond or Message handles coordination better, so it is not worth a slot.""")

n('Empty Pack', '000002', 'CBC', """Empty Pack lets Cyrus carry weapons, documents or stolen goods through a checkpoint in a bag that looks empty to a casual search. A guard who reaches inside can still find them, and the weight is unchanged. It is a planned infiltration tool, so a scroll or wand suits it better than a slot.""")

n('Everlight', '000001', 'DDD', """Everlight gives the group a permanent light source for the price of a cheap gem, which a human who cannot see in the dark will appreciate. The Light cantrip and an ordinary lantern already cover that need, so it is not worth a slot.""")

n('Expeditious Excavation', '010001', 'DDD', """Expeditious Excavation digs a small pit instantly, which can uncover something buried or knock down a creature standing on loose ground. It needs a touch and the right ground, and Trip with Aspera knocks enemies down more reliably. It has too few uses to justify a slot.""")


# ───────────────────────── batch 21: remaining entries, rank 2 ─────────────────────────
n('Explosive Dust', '100000', 'DDD', """Explosive Dust deals a few points of fire damage to an enemy that walks through four squares beside Cyrus, and each square works only once. Aspera's reach and Reactive Strike already punish enemies who approach him far more, so the dust adds almost nothing for two actions and a slot.""")

n('Extract Poison', '100002', 'CCD', """Extract Poison's real use is neutralising a poison that has been found, such as a poisoned goblet at a banquet, an assassin's coated blade or a trapped needle, which suits the courts and intrigues where Cyrus does his negotiating. The coating on Aspera afterwards is a small bonus to his next hit. It needs the poison to be detected first and a successful counteract check, so a scroll carried into dangerous company is the best way to have it.""")

n('Falsify Heat', '000001', 'DCD', """Falsify Heat helps a disguise or a hiding place hold up against creatures that sense heat, and it can let a living infiltrator pass for an undead servant among undead. Those situations are narrow and come as part of a plan, so a scroll is the most it deserves.""")

n("Familiar's Resurrection", '000001', 'DCD', """Familiar's Resurrection matters to Cyrus from level 9, when the Witch Dedication gives him a familiar that also supplies his witch cantrip. Bringing it back at once avoids the downtime normally needed to replace it, but it needs a slot high enough for the familiar's level, which at level 9 means rank 5. A scroll kept for the occasion is better than a prepared slot.""")

n('Far-Flung Fetch', '000002', 'CCD', """Far-Flung Fetch lets Cyrus take a key from a table across the room, lift a document from a desk under a guard's nose or grab an item from a trap's reach, quietly and in a single action. It cannot take anything held by a creature, and Telekinetic Hand moves small objects at no cost when speed and secrecy do not matter. It is worth a scroll for a planned theft.""")

n('Fear the Sun', '003000', 'CDD', """Fear the Sun dazzles its target even on a successful save and for a whole minute on a failure, which gives each of its attacks a one-in-five chance to miss, and it can go into a Spellstrike as a Fortitude payload. Dazzled is a modest penalty for a rank-2 slot, and the strong result needs a critical failure. Heightened to rank 6 it reaches ten enemies, which makes it a more interesting group debuff from a high slot.""")

n('Feast of Ashes', '002000', 'DDD', """Feast of Ashes is a slow curse for a prisoner or a long-standing enemy rather than a fight, since it takes a whole turn and does little in the moment beyond fatigue. A week of fatigue lowers an enemy's AC and saves by 1, which could matter against someone the group will meet again, but that is a narrow use for a whole turn and a slot.""")

n('Final Sacrifice', '500000', 'DDD', """Final Sacrifice needs a minion, and the only one Cyrus will have is the familiar from his Witch Dedication, which also supplies his witch cantrip. Blowing it up costs him that familiar until it can be replaced, which is far too high a price for one burst of fire.""")

n('Fireproof', '000001', 'DDD', """Fireproof protects a scroll case, a rope bridge or a cart from fire, which can matter when the group expects fire magic or a burning building. It protects objects rather than people and the need is rare, so it is not worth a slot or an item.""")

n('Flame Wisp', '100000', 'CDD', """Flame Wisp adds a little fire damage to Cyrus's next three hits, and a Spellstrike with a fire spell such as Ignition replaces each wisp as it is used, so the bonus can last the whole minute. Even so, 1d4 on each hit is very little for two actions and a rank-2 slot, and a property rune on Aspera does more without either. It is a weak use of a slot.""")


# ───────────────────────── batch 22: remaining entries, rank 2 ─────────────────────────
n('Floating Harness', '000001', 'DDD', """Floating Harness keeps the familiar that Cyrus gains at level 9 with him when he flies or climbs. A familiar can usually ride on his shoulder or in a pack for the same effect, so it is not worth a slot or an item.""")

n('Frozen Lungs', '201000', 'CDD', """Frozen Lungs can go into a Spellstrike as a Fortitude payload, and against a spellcaster it keeps hurting every time the enemy casts for a minute, which punishes the creatures most likely to fail a Fortitude save. Its first hit is below the usual damage for its rank, and against an enemy that does not cast or speak it adds nothing after that. It does nothing to undead or constructs. It is worth a slot for a fight against a living enemy caster.""")

n('Ghostly Carrier', '000101', 'DDD', """Ghostly Carrier lets Cyrus deliver touch spells at long range, but Spellstrike already carries his touch spells to the end of Aspera's reach with the Strike's attack roll. Using the carrier would mean giving up Spellstrike for his spell attack modifier, against a distant target, after spending two actions and a slot. It works against his plan rather than with it.""")

n('Glacial Causeway', '010030', 'CDD', """Glacial Causeway gives Cyrus a free Stride every turn while he stays on the path, which is valuable to a magus whose turns are short of actions, and it slows enemies who try to cross or follow it. It only helps in a fight that runs along a straight line, such as a corridor, a bridge or a road, and it slows his allies as much as his enemies. Haste gives a more flexible extra action from rank 3, so this is a narrow choice.""")

n('Helpful Reload', '000100', 'DDD', """Helpful Reload saves an ally with a crossbow or firearm an action each round, but it costs Cyrus his reaction, which he needs for Reactive Strike, and a slot. It is only worth considering alongside an ally who depends on a reloading weapon.""")

n('Helpful Scribe', '000001', 'DDD', """Helpful Scribe saves time copying a document, which can matter when a book has to be returned or cannot be taken. It requires an action every round to keep it going and copies only ten pages, so a few minutes of copying by hand does nearly as much. It is not worth a slot.""")

n('Helpful Wood Spirits', '012001', 'CDD', """Helpful Wood Spirits can make enemies off-guard without anyone flanking them, which turns on Laughing Shadow's extra damage and helps his allies' attacks too. The spirits cannot be attacked or dispersed. Their area is small and a successful Reflex save avoids the effect, and keeping them working costs the action he needs for recharging his Spellstrike. Off-guard is usually easy for him to get through flanking or, from level 7, Improvise Strategy, so this is a narrow option.""")

n('Illusory Shroud', '000002', 'CCD', """Illusory Shroud lets a scout hide in plain sight for a minute, which can get an ally across an open room unseen. A minute is short for an infiltration, and Invisibility does the job more reliably from the same rank, so it is a minor option that a scroll covers.""")

n('Infernal Supervision', '000002', 'DCD', """Infernal Supervision gives Cyrus temporary training in Legal Lore, which could help him through a contract, a trial or a dispute over a law in a court where he is negotiating. Its other bonuses go to skills he does not rely on, and its unholy trait may matter to allies or institutions that oppose it. A scroll for a legal confrontation is the most it deserves.""")

n('Instant Armor', '000203', 'CCB', """Instant Armor lets Cyrus attend a court, sleep or travel unarmoured and be in his lattice armour within a single action when trouble starts, rather than spending minutes putting it on. For someone who spends much of his time negotiating in places where armour would cause offence, that protection against an ambush is worth having. Since it lasts a day and is cast in the morning or before an audience, a wand is the natural way to carry it.""")


# ───────────────────────── batch 23: remaining entries, rank 2 ─────────────────────────
n('Iron Gut', '000002', 'DCD', """Iron Gut is a smuggling spell: a key, a vial, a letter or a ring can pass through a thorough search inside Cyrus's stomach. That suits an infiltration where the group must give up its belongings at a gate, but it holds only one small object and the need comes with a plan. A scroll carried for that purpose is the right way to have it.""")

n('Lock Item', '010000', 'CDD', """Lock Item can stop an enemy from dropping its weapon to draw a potion, a wand or another weapon, or it can protect Aspera from being disarmed for a minute. Neither use comes up often, and in a fight the effect on an enemy is mainly an extra action and a save when it wants to change what it holds. It is a narrow use of a rank-2 slot.""")

n('Magic Mouth', '000002', 'CCD', """Magic Mouth leaves a warning, a greeting or a signal that plays when something happens, such as someone entering a room the group has left. Embed Message does the same with a choice of voice and language, though Magic Mouth can also be placed on a creature that is not willing. A scroll is enough for the rare plan that needs it.""")

n('Magnetic Attraction', '010001', 'CDD', """Magnetic Attraction can take keys, coins or a dagger from across a room, or try to pull a small metal weapon from an enemy's grip at range. Disarming with a spell attack roll usually only loosens the grip, and only small weapons and objects qualify. Its uses are scattered and minor, so it rarely earns a slot.""")

n('Magnetic Repulsion', '000100', 'DDD', """Magnetic Repulsion gives a small defence against metal weapons at a heavy cost. Aspera is a metal-headed polearm, so every Strike would need an extra action, which makes Spellstrike almost impossible to fit into a turn, and his lattice armour, woven from metal cables, would leave him slowed as well. It works directly against his fighting.""")

n('Metal Reverberation', '300000', 'CDD', """Metal Reverberation deals small sonic damage around a metal object each round, which can include a metal-armoured enemy and anyone standing beside it. Keeping it going costs the action he needs for recharging his Spellstrike, the damage is low for a slot, and it reaches allies who are fighting next to the target. It is not a good trade for a magus.""")

n('Misdirection', '000002', 'CCD', """Misdirection disguises a magic item or a creature's magic as something else, such as making Aspera read as the aura of an ordinary tool or making an enchanted person appear unremarkable to a detection spell. Disguise Magic covers the same need more simply, and the occasions are planned, so a scroll is enough.""")

n('Pave Ground', '000020', 'DDD', """Pave Ground clears a path through rubble or sand so that Cyrus and his allies can move freely, which suits a fighter who depends on reaching flanking squares. It costs an action each round to keep, which he needs for recharging, and it only works on earthen terrain. Fights on such ground are rare enough that it is not worth a slot.""")

n('Peaceful Rest', '000001', 'DCD', """Peaceful Rest preserves a fallen ally until they can be raised and stops an enemy necromancer from using the dead, which can matter after a hard fight. A divine ally can usually cast it, so Cyrus needs it only as a scroll for when no one else can.""")

n('Penumbral Disguise', '000001', 'DDD', """Penumbral Disguise hides a creature's identity in the dark, which could keep Cyrus from being recognised on a night-time errand. Most enemies who matter can see in the dark, and a hood or Illusory Disguise does as much, so it is not worth a slot.""")


# ───────────────────────── batch 24: remaining entries, rank 2 ─────────────────────────
n('Persistent Servant', '000001', 'DDD', """Persistent Servant keeps a camp or a lodging tidy. That is not a problem the group needs magic for, so it is not worth a slot or an item.""")

n('Phantom Crowd', '010001', 'CCD', """Phantom Crowd can give a speech the look of popular support, cover a door with bodies or make a street look busy enough to hide in. It grants no bonus to Diplomacy by its wording, so its social effect depends on how the GM reads a cheering crowd, and anyone who looks closely can see through it. Sustaining it costs an action each round. A scroll for a planned public scene is the most it deserves.""")

n('Piercing Jet', '300000', 'CDD', """Piercing Jet is a plain attack spell that a Spellstrike delivers with Aspera's attack roll, with damage that keeps pace with the better attack spells at each rank. Its only extra is ignoring a little Hardness, which matters when breaking an object. Briny Bolt deals the same damage and blinds on a hit, so Piercing Jet is worth a slot only for physical damage against an enemy that resists water or bludgeoning.""")

n('Radiant Field', '002001', 'CCD', """Radiant Field lights up a battlefield and counters darkness spells, and against creatures with light blindness, such as many underground dwellers, it can keep them blinded. It takes a whole turn and works only against those particular enemies or effects, so a scroll for a fight underground is the right way to carry it.""")

n('Retrieving Hook', '000030', 'CDD', """Retrieving Hook can pull an ally out of danger for a single action, or drag an enemy caster or archer into Aspera's reach. Pulling an enemy right next to Cyrus is not ideal for a reach fighter, who would rather it stood two squares away, and the forced movement does not provoke Reactive Strike. It can go into a Spellstrike since it uses a save, but Acid Grip moves an enemy where he chooses and further. It is a narrow rescue tool.""")

n('Rubble Step', '010000', 'DDD', """Rubble Step slows pursuers following a fleeing ally, but only along the ally's own path and only for two rounds of movement. Cyrus wants enemies to come to him, not to be slowed behind someone else, so it has little use for him.""")

n('See Invisibility', '000003', 'CCC', """See Invisibility lets Cyrus target an invisible enemy with only a one-in-five chance to miss, which matters a great deal against an invisible caster or assassin. See the Unseen does the same for creatures and also reveals incorporeal creatures behind surfaces and helps him see through illusions, so this legacy version is the weaker of the two. A scroll covers it when the threat is known.""")

n('Shape Wood', '000001', 'DDD', """Shape Wood can produce a crude plank, wedge or club from a log, which a group with an axe can usually manage. It does nothing in a fight, so it is not worth a slot or an item.""")

n('Shift Perspective', '000002', 'CCD', """Shift Perspective lets Cyrus look over a wall, around a corner or into a courtyard by throwing a coin there, without exposing himself. It needs line of sight to the landing spot and lasts only a minute, so it suits a quick look before an assault. A scroll covers that need.""")

n('Slough Skin', '000101', 'DCD', """Slough Skin protects only against persistent acid, contact poisons and other effects that cling to the skin, which come from a narrow group of enemies such as oozes and some dragons. It does not help against grabs. Against such an enemy a scroll read beforehand is enough, so it is not worth a slot.""")


# ───────────────────────── batch 25: remaining entries, rank 2 ─────────────────────────
n('Spectral Hand', '000101', 'DDD', """Spectral Hand lets Cyrus deliver touch spells at a distance, but Spellstrike already carries them to the end of Aspera's reach with the Strike's attack roll. Using the hand would mean giving up Spellstrike for his spell attack modifier, after spending two actions and a slot, with damage to him if the hand is hit. It works against his plan.""")

n("Spy's Mark", '000003', 'CBC', """Spy's Mark turns a brief visit into lasting surveillance. Touching a wall during an audience, a dinner or a search leaves a point through which Cyrus can later watch and listen to the room from outside, which suits the intrigue and investigation he leads. The symbol is visible and can be scrubbed off by anyone who notices it, so it must go somewhere unremarkable. A scroll or wand used for a planned infiltration is the best way to carry it.""")

n('Steel Fortifications', '010001', 'CCD', """Steel Fortifications builds obstacles that slow enemies crossing an open approach and give cover to small or prone allies. They do not block movement or give cover to standing creatures of normal size, and they take a whole turn to create. Their value is in preparing a position before an attack that the group can see coming, so a scroll suits it better than a slot.""")

n("Summoner's Precaution", '000100', 'DDD', """Summoner's Precaution requires an eidolon, which Cyrus does not have. It has no use for him.""")

n("Summoner's Visage", '000001', 'DDD', """Summoner's Visage requires an eidolon, which Cyrus does not have. It has no use for him.""")

n('Thermal Remedy', '000300', 'CCB', """Thermal Remedy turns a meal into protection for the whole group, giving everyone temporary Hit Points before a fight they can see coming. At rank 2 the amount is small and the hour is short, but from rank 4 it gives 10 temporary Hit Points and fire resistance to everyone for two hours, and at rank 7 it covers a full day's travel. It needs a minute and some food, so it is cast before a fight rather than in one, which makes a wand used each day the natural way to have it.""")

n('Thunder Echo', '000003', 'CBB', """Thunder Echo helps the whole group find secret doors, hidden compartments and lurking creatures across a large area, and it passes through walls, so it covers a whole floor of a building at once. The bonus applies to every creature, so enemies searching for a hidden ally gain it too. It is a spell for searching a site, which makes a scroll or wand the natural way to have it.""")

n('Timely Reminder', '000001', 'DDD', """Timely Reminder delivers a short message to Cyrus later, which a note in his pocket does as well. The rank-5 version can deliver a timed message to an ally, but Sending does more for a similar slot. It is not worth a slot or an item.""")

n('Timely Tutor', '000001', 'DDD', """Timely Tutor lets the familiar Cyrus gains at level 9 attempt a knowledge check with his help, but Cyrus is trained in more Lores than the familiar and makes better checks himself. It adds nothing he lacks.""")

n('Tracing Bond', '000002', 'CCC', """Tracing Bond suits a day when the group splits up, such as when Cyrus negotiates in a palace while an ally scouts outside, since each knows where to find the other and can call for help once. It gives no details beyond the signal, and Message or Sending carries actual words. A scroll or wand for such days is enough.""")


# ───────────────────────── batch 26: remaining entries, rank 2 to 3 ─────────────────────────
n('Tremorsense', '000002', 'CCC', """Tremorsense lets Cyrus locate an invisible creature that is walking near him, which turns it from undetected into merely hidden and lets him aim at its square. It also warns of burrowing enemies. It does nothing against fliers or creatures that stand still, and See the Unseen deals with invisibility better, so it is a backup for a scroll or a long-lasting wand rather than a slot.""")

n('Umbral Extraction', '100001', 'DDD', """Umbral Extraction depends on a Thievery check to Steal from an enemy caster within reach in the middle of a fight, and the spell it takes is chosen at random and is one rank below the slot spent. The trade is uncertain at best and costs him the actions he needs for Spellstrike, so it is not worth a slot.""")

n('Uncover Device', '000001', 'DDD', """Uncover Device helps disarm one metal trap or lock, which is the job of the ally who handles Thievery. A +2 bonus for one device does not justify a slot or an item for Cyrus.""")

n('Vanish Weapon', '020000', 'CDD', """Vanish Weapon lets Cyrus try to Disarm an attacker without letting go of Aspera, and a weapon it knocks free is taken away rather than left on the ground. It uses his spell attack modifier against the attacker's Reflex DC, and a Disarm usually only loosens a grip unless it critically succeeds. It costs his reaction, which he keeps for Reactive Strike, so it suits a fight against one enemy whose weapon is its main threat.""")

n('Veil Of Spirits', '002000', 'DDD', """Veil of Spirits takes a whole turn and dazzles everyone who starts a turn in it, allies included. Its weakness to spirit damage only helps an ally who deals spirit damage, and Cyrus does not, so for him it is a turn spent on a mild penalty that hampers his own side as well.""")

n('Voice on the Breeze', '000002', 'DCD', """Voice on the Breeze sends a one-way message to a place rather than a person, such as a safe house or an ally's camp, which works only if someone is there to hear it. Sending reaches a particular creature and allows a reply, so this is useful mainly as a cheaper scroll for leaving word at a known location.""")

n("Warrior's Regret", '201000', 'CDD', """Warrior's Regret punishes an enemy for attacking, and it can go into a Spellstrike since it targets Will. Most enemies damage only one or two creatures a turn, so the damage is small, and it is largest against creatures with area attacks or many attacks. It never stops the enemy fighting, so it is a weak use of a rank-2 slot.""")

n('Watchdog', '000002', 'DDD', """Watchdog lets the familiar Cyrus gains at level 9 stand guard over a camp's entrance and show him whoever approaches. Alarm does the same job from a rank-1 slot, or a cheap wand, without putting the familiar in harm's way, so this is not worth a slot.""")

n('Waterproof', '000001', 'DDD', """Waterproof keeps a spellbook, a map or a pack dry while crossing a river. Oilcloth and a sealed case do the same, so it is not worth a slot or an item.""")

n('Bind Undead', '010001', 'DDD', """Bind Undead turns a weak mindless undead into a servant for a day, which can carry loads or walk ahead to set off traps. It affects only undead far below Cyrus's level, and in a fight commanding the minion costs the action he needs for recharging his Spellstrike, so it adds little.""")


# ───────────────────────── batch 27: remaining entries, rank 3 ─────────────────────────
n('Blastback', '300010', 'CDD', """Blastback turns a fall into an attack: Cyrus can leap from a balcony or a wall into a group of enemies and land unhurt while damaging everyone around him. It only works when he falls, which needs a height to drop from, its damage is modest for rank 3, and it hits allies near his landing point as well. As protection against falling it overlaps with Gentle Landing. It is a narrow choice that costs his reaction.""")

n('Bottomless Stomach', '000002', 'DCD', """Bottomless Stomach can carry a whole set of small weapons, tools and documents past a search, more than Iron Gut can, provided no one looks into the carrier's mouth. Larger items such as Aspera do not fit. It is a smuggling tool for a planned infiltration, so a scroll is the most it deserves.""")

n('Bracing Tendrils', '000200', 'CCD', """Bracing Tendrils protects against being shoved off a ledge, pulled out of position or blown away, which matters against an enemy built around forced movement or on a battlefield with a drop. Most fights involve nothing of the kind, so it is worth a scroll for a fight near a cliff or against such an enemy.""")

n('Burning Trail', '210000', 'DDD', """Burning Trail works on a familiar, which Cyrus gains at level 9, and could let it draw a line of fire across a battlefield. It costs his two actions plus an action to command the familiar, and it puts the familiar in the middle of the fight, where it is fragile and its loss costs him his witch cantrip. It is not worth a slot.""")

n('Chosen Gravity', '000020', 'CCD', """Chosen Gravity lets Cyrus or an ally walk up walls and across ceilings at full speed, which can reach an archer on a balcony or cross a pit. Gecko Grip does much the same from rank 2 and becomes one of his studious spells at level 7, so Chosen Gravity's extra is mainly its use on an ally at range. A scroll covers that.""")

n('Croak Voice', '122000', 'BDD', """Croak Voice is a good answer to an enemy spellcaster, because even a successful save leaves it losing one spell in five for a minute unless it spends actions massaging its throat, and a failure also hurts it every time it casts. It targets Fortitude, which is usually a caster's weakest save, has no incapacitation trait and can go into a Spellstrike. Against creatures that neither cast nor speak it does nothing, so it is a spell to prepare when an enemy caster is expected.""")

n('Cup of Dust', '002000', 'CDD', """Cup of Dust can go into a Spellstrike, and a failed save leaves the target fatigued, with −1 to AC and saves, for the rest of the fight and the day. That is a small penalty for a rank-3 slot, and the hourly damage matters only to a prisoner or an enemy the group will meet again. It is a weak debuff in a fight.""")

n('Distracting Chatter', '003000', 'BDD', """Distracting Chatter makes its target off-guard even on a successful save, which lowers its AC for every ally and turns on Laughing Shadow's extra damage without anyone having to flank. On a failure that lasts three rounds, covering Cyrus's next Spellstrike as well as his allies' attacks. Delivered through a Spellstrike, the Strike itself does not gain from it, but every attack after it does, including his Reactive Strike.

Off-guard is often available from flanking, so it matters most against an enemy that is hard to surround, such as one in a corridor or a flier. The penalty to auditory abilities also hampers enemies that use sound or speech.""")

n('Dividing Trench', '010001', 'CCD', """Dividing Trench gives allies cover in open ground and slows enemies crossing it, which can help hold a position in the field. It takes a whole turn, needs soft earth and lasts only a minute, so it suits a prepared defence more than a fight that has already begun. A scroll covers that.""")

n('Elemental Annihilation Wave', '300010', 'CDD', """Elemental Annihilation Wave's two-action version is a long cone that works with Expansive Spellstrike and can reach more enemies than the short cones available at this rank. Its damage is low for rank 3 and grows only every second rank, and the push in the stronger versions moves enemies out of his reach. Rank-3 slots have better area spells.""")


# ───────────────────────── batch 28: remaining entries, rank 3 ─────────────────────────
n("Familiar's Call", '000001', 'DDD', """Familiar's Call brings back the familiar Cyrus gains at level 9 from a scouting trip or out of danger. A familiar that has been sent away can usually return on its own, and the occasions when it is trapped far off are rare, so it is not worth a slot or an item.""")

n('Familiar’s Face', '000003', 'CBC', """Familiar's Face turns the familiar that Cyrus gains at level 9 into a scout he can see through, so he can look into a building, a camp or a dungeon level without exposing himself or his allies. A familiar with the ability to fly makes this especially useful, and he can speak through it to deliver a message. It relies on the familiar's own senses, the familiar is fragile if discovered, and sustaining it occupies him while it lasts. It is a good tool for scouting before an infiltration, and a scroll or wand used for that purpose saves his slots.""")

n('Far Reach', '000002', 'CCD', """Far Reach lets Cyrus pull a lever, take a key, open a door or examine an object across a chasm or behind a trap without going there. It only allows Interact actions, so it does nothing in a fight, and Telekinetic Hand covers many of the same tasks as a cantrip. A scroll for an unusual obstacle is enough.""")

n('Feet to Fins', '000020', 'DDD', """Feet to Fins helps only in or under water, and it leaves the creature almost unable to move on land. Fights in water are rare, and Water Breathing and a rope cover most underwater needs, so it is not worth a slot.""")

n('Firework Blast', '402000', 'CDD', """Firework Blast can blind several enemies for a round, but only those that fail both their Reflex and their Fortitude saves, so few will be affected in a typical fight. Its damage is lower than Fireball's at the same rank, and the burst is too large for Expansive Spellstrike without catching Cyrus and his allies. It is a direct-cast area spell that rarely does better than the alternatives.""")

n('Garden of Stone', '330000', 'CDD', """Garden of Stone damages a group, splits it around a new obstacle and slows everyone nearby for a minute. It takes a whole turn, so it cannot go into a Spellstrike, its damage is moderate, and the difficult terrain hampers Cyrus and his allies as well. It suits a caster who stands back more than a magus who needs to move freely to flanking squares.""")

n('Ghost Rush', '000030', 'CDD', """Ghost Rush moves Cyrus a long way across rubble, through bars or past hazards for two actions, which can reach an enemy behind obstacles. Its bonus is a status bonus, so it replaces Laughing Shadow's rather than adding to it, and Dimensional Assault already carries him past most obstacles for one action while recharging his Spellstrike. It is rarely the better choice.""")

n('Gleaming Pet', '002000', 'DDD', """Gleaming Pet works on the familiar Cyrus gains at level 9, but only creatures beside the familiar are affected, which means putting a fragile familiar next to enemies. Losing it costs him his witch cantrip until it is replaced, so this is not worth a slot.""")

n('Heatvision', '000003', 'CCC', """Heatvision lets Cyrus see living enemies through darkness, fog and smoke, which Darkvision does not do, so an enemy using a smoke or mist effect gains no concealment from him. It does not show undead or constructs, and it gives no detail about the surroundings, so it complements Darkvision rather than replacing it. A scroll or wand for a fight against such tactics is the best way to have it.""")

n('Horde of Underlings', '210000', 'DDD', """Horde of Underlings deals a little automatic damage spread across enemies each round and gets in their way, but any area effect destroys the whole horde. It costs a whole turn to cast and an action every round to keep, which is the action Cyrus needs for recharging his Spellstrike. The damage does not repay that cost.""")


# ───────────────────────── batch 29: remaining entries, rank 3 ─────────────────────────
n('Hypnotic Pattern', '030000', 'BDD', """Hypnotic Pattern works as Hypnotize does: it dazzles everything inside it with no save and can hold weaker enemies fascinated, which keeps guards or reinforcements out of a fight. It can go into a Spellstrike through Expansive Spellstrike, since it targets Will. Keeping it in place costs an action each round, and fascination ends when the creature is attacked, so it suits holding back enemies the group is not fighting yet. Unlike Hypnotize, it lacks the subtle trait, so anyone watching can tell it was cast.""")

n('Inertia Lock', '000002', 'DCD', """Inertia Lock fixes an object in place, which can anchor a rope in midair, wedge a door, hold a pole as a step or keep a trapdoor from opening. It is a flexible tool for an obstacle, but it does nothing in a fight and the need is rarely urgent. A scroll covers the occasional use.""")

n('Insect Form', '200010', 'DDD', """Insect Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade, and he cannot cast spells. Its fixed attack bonus soon falls behind his own, and everything his fighting depends on stops working while he is in it.""")

n('Instant Parade', '000002', 'DCD', """Instant Parade lets the group move through a street hidden inside a crowd, or send the crowd one way while they slip off another. A parade appearing out of nowhere draws attention to itself, and anyone who disbelieves it sees everyone inside, so it suits a chase or a distraction more than a quiet infiltration. A scroll is the most it deserves.""")

n('Invent Code', '000002', 'CCC', """Invent Code lets Cyrus and his allies plan openly in a court, a tavern or a prison without being understood, and write notes that no one else can read. It covers only four people, so one member of the group is left out, and the code itself marks them as a group with something to hide. It suits a day of public intrigue, for which a scroll or wand is enough.""")

n('Iron Rain', '520000', 'BDD', """Iron Rain matches Fireball's damage over the same area once the bleed is counted, and leaves the area difficult terrain for a minute, which slows enemies trying to reach his allies. Piercing damage also avoids the fire resistance that so often blunts Fireball. The burst is too large to place through Expansive Spellstrike without catching himself and his allies, so it is cast directly at a group before the two sides meet, and undead and constructs ignore the bleed.""")

n('Lotus Walk', '000020', 'DDD', """Lotus Walk helps only where there is water to cross, which rarely matters, and Water Walk does the same job for several allies. It is not worth a slot.""")

n('Meld into Stone', '000002', 'DDD', """Meld into Stone hides Cyrus inside a wall or a boulder, which can help him evade pursuit or wait out a patrol. One with Stone does the same and can also turn him into a stone for 8 hours, so there is no reason to prefer this legacy version.""")

n('Mind of Menace', '002200', 'CCB', """Mind of Menace gives Cyrus a day-long defence against the mental magic that powerful enemies use to dominate, confuse or terrify, and it frightens the attacker when it works. It costs his reaction when it triggers, and a successful save gives him nothing. Because it lasts a day and is cast in the morning, a wand is the natural way to carry it, so that it costs no slot on the days when mental attacks are expected.""")

n('Nothing Up My Sleeve', '000002', 'DCD', """Nothing Up My Sleeve lets Cyrus carry small weapons, scrolls or documents through a search unseen, since no one else can find the spaces. It holds only a little and lasts an hour, so it is a smuggling tool for a planned infiltration that a scroll covers.""")


# ───────────────────────── batch 30: remaining entries, rank 3 ─────────────────────────
n('Noxious Metals', '401000', 'CDD', """Noxious Metals is a large area of moderate poison damage, with an extra effect only against plant and wood creatures. Many enemies fought in groups, such as undead and constructs, are immune to poison, and the burst is too large for Expansive Spellstrike without catching Cyrus and his allies. Fireball and Iron Rain do more from the same rank, so it is a choice only against a plant-based enemy.""")

n('One with Stone', '000002', 'CCD', """One with Stone lets Cyrus hide inside a wall or pass as a boulder while a patrol searches, and the eight-hour version can hide him through a night. It is a solitary escape or ambush tool that leaves him unable to help his allies while it lasts, so a scroll covers the occasions when he needs it.""")

n('Ooze Form', '200000', 'DDD', """Ooze Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade, and he cannot cast spells. Its low AC and fixed attacks make it worse than his normal fighting in every respect that matters to him.""")

n('Overload Connection', '300000', 'CDD', """Overload Connection becomes usable at level 9, when the Witch Dedication gives Cyrus a familiar, and a familiar placed behind a group of enemies turns the line between them into repeated area damage. The damage is below the usual for its rank, mindless creatures are immune to mental damage, and keeping it going costs the action he needs for recharging his Spellstrike. It also puts the familiar where enemies can reach it. It is a narrow option once he has a familiar.""")

n('Perceive the Threads of Fate', '000300', 'DDD', """Perceive the Threads of Fate requires a Mythic Point to cast, which only a mythic character has, and Cyrus is not one. It has no place in his spellbook.""")

n("Perseis's Precautions", '000100', 'DDC', """Perseis's Precautions improves one creature's initiative for one fight, and only if that fight starts within ten minutes. Cyrus already has Incredible Initiative and can plan his initiative with Warfare Lore, so the spell would serve an ally better, and a rank-3 slot and a whole turn of actions is a high price for one better roll. A wand used before a fight the group can see coming is the only sensible way to have it.""")

n('Pillar of Water', '010010', 'DDD', """Pillar of Water can let the group swim up to a high ledge or put out a fire, but it takes a whole turn and has no real use in a fight. It is not worth a slot.""")

n('Rally Point', '000030', 'CCD', """Rally Point gives Cyrus a one-action escape to a spot he chose in advance, but Dimensional Assault already teleports him for one action and recharges his Spellstrike as it does so. The rank-7 version is more interesting, letting the whole group fall back to a safe square in an emergency. It is a scroll for a planned retreat rather than a prepared spell.""")

n('Restraining Chains', '032000', 'CDD', """Restraining Chains is taken here to use a Reflex save, as Tether does. It keeps an enemy near one spot even on a successful save, which stops a skirmisher or caster from fleeing out of Cyrus's reach and, on a failure, lowers its AC and Reflex. Its range is long and it has no incapacitation trait. The chain is weak enough to break in a round or two, and Tether does much the same from a rank-1 slot.""")

n('Rouse Skeletons', '220000', 'DDD', """Rouse Skeletons is not a minion spell, but a moving area of difficult terrain with light damage. Its damage is very low for rank 3, and moving it costs the action he needs for recharging his Spellstrike each round. It is not worth a slot.""")


# ───────────────────────── batch 31: remaining entries, rank 3 ─────────────────────────
n('Sand Form', '000300', 'BBB', """Sand Form is a strong defence for someone who fights at the front, since most weapons and claws deal piercing or slashing damage, and resistance 5 at rank 3 takes a large share off each hit. Immunity to bleed adds to it. The duration shortens with every hit it reduces, but ten hits usually outlast a fight.

It costs two actions, so it is best cast just before a fight the group can see coming, on Cyrus or on the ally who will take the most blows. A scroll or wand used that way covers it without a slot, and a prepared slot is worth it on a day of fighting armed enemies.""")

n('Scrying Ripples', '000002', 'DDD', """Scrying Ripples lets Cyrus spy through a fountain, a stream or a waterfall nearby, but only where water flows and only from a fixed angle. Clairvoyance and Scouting Eye do the same job without depending on plumbing, so it is not worth a slot.""")

n('Sea of Thought', '030000', 'BDD', """Sea of Thought makes an area hard to cross for a whole minute for two actions and no upkeep, and enemies who fail their saves inside it can barely move. That can pin a group in place while Cyrus and his allies fight from its edge, and it targets Fortitude, which suits nimble enemies. Through Expansive Spellstrike the burst would usually include Cyrus himself, so it is better cast directly before the two sides meet, and it slows allies who step into it as well.""")

n('Secret Page', '000001', 'DDD', """Secret Page hides a document or a page of a spellbook in plain sight, which can protect secrets carried through a search. A cipher or a hidden compartment does much the same, and it rarely matters, so it is not worth a slot or an item.""")

n('Shift Blame', '000002', 'CCD', """Shift Blame can undo a social blunder, such as a failed bluff or a careless insult, by making the listener remember someone else saying it, or make a witness misremember who struck the first blow. The target may still question a memory that does not fit what it knows, and a success tells it a spell was cast. Outside a fight Cyrus can hold a scroll ready during a tense negotiation, which is the best way to carry it.""")

n('Shifting Sand', '030000', 'CDD', """Shifting Sand turns an area of open ground into a slow, treacherous mire, but it takes a whole turn to create, needs earth or sand, and an action each round to move, which he needs for recharging his Spellstrike. Its strongest effect, immobilizing a creature, comes only on a critical failure. It is a poor trade for a magus.""")

n('Shrink Item', '000002', 'CCB', """Shrink Item lets the group carry a boat, a ladder, a barricade, a tent or a cart's worth of supplies in a pocket, and restore it in a moment where it is needed. It is also a way to smuggle a large object past a gate. It does not work on magic items, and its uses come with planning, so a wand used during daily preparations is the natural way to have it.""")

n('Sparkleskin', '002000', 'CCC', """Sparkleskin on Cyrus dazzles enemies who hit him from beside him, making their next attacks less reliable, but enemies attacking from reach are not affected, and allies beside him are dazzled too. The Deception bonus is to skills he does not use. It is a small defence that a wand or scroll can provide before a fight.""")

n('Speak With Magic', '000003', 'CBC', """Speak with Magic turns every ward, trap and enchanted object at a scene into a witness that can describe who made it and who has passed by. For the group's investigator that is a strong tool, though the answers come from a viewpoint that does not notice what a person would. Since investigations can be planned, a scroll is the right way to carry it, heightened to rank 4 when the magic may be of another tradition.""")

n('Spontaneous Cartography', '000002', 'CCC', """Spontaneous Cartography gives a quick map of the surrounding area, which helps a group lost in wilderness or arriving in an unfamiliar region. It shows only rough features, and Survival and a local guide do much the same, so a scroll for an expedition is enough.""")


# ───────────────────────── batch 32: remaining entries, rank 3 to 4 ─────────────────────────
n('Time Pocket', '000002', 'CBC', """Time Pocket is a near-perfect way to get a small item through a search: the item simply does not exist until Cyrus dismisses the spell, and then it appears in the hands of whoever held it. A dagger, a key or a wand can be carried into a palace or a prison this way with nothing to find. It takes a minute and the need comes with a plan, so a scroll or wand suits it better than a slot.""")

n('Tiny Wings', '000001', 'DDD', """Tiny Wings lets the familiar Cyrus gains at level 9 fly for an hour, which helps it scout. A familiar can simply be given the flier ability permanently, so a slot or item for this adds nothing.""")

n('Travel by Turtle', '000002', 'DDD', """Travel by Turtle requires a Mythic Point, which only a mythic character has, and Cyrus is not one. Its use, carrying a traveller across water, is also one that a boat covers. It has no place in his spellbook.""")

n('Wall of Shadow', '020000', 'CCD', """Wall of Shadow does not blind anyone; it blocks sight across a line, so enemy archers and casters without darkvision on the far side cannot target the group. Cyrus lacks darkvision too, so he cannot see past it either, but that matters little to someone who fights in reach of his enemies. Many monsters see in the dark until the spell is heightened, and it takes a whole turn, so it is a scroll for covering a retreat or an approach rather than a prepared spell.""")

n('Wall of Virtue', '100000', 'DDD', """Wall of Virtue does not stop anyone crossing it, and its damage harms only evil creatures and undead, each part of it only one of those. Against anything else it is a bright light that took a whole turn to make. It is not worth a slot.""")

n('Weapon Tide', '300000', 'CDD', """Weapon Tide's two-action version is a long cone of physical damage that works with Expansive Spellstrike, and choosing the damage type lets Cyrus avoid a resistance or exploit a weakness. Its damage is below the usual for rank 3, though it catches up at higher ranks, and the stronger versions take too long to set up for a magus. Lightning Bolt and Gravity Wave do more from the same slot.""")

n('Web of Eyes', '000201', 'CCC', """Web of Eyes lets one ally's sight serve the whole group, which is strongest against an invisible enemy: if one ally can see it with See the Unseen, everyone else can target it too. It costs that ally an action each round, and only one creature can share at a time. It is a good answer to a specific threat, so a scroll or wand used when invisible enemies are expected is the right way to have it.""")

n('Aerial Form', '200030', 'DDD', """Aerial Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade, and he cannot cast spells. Fly gives him flight at the same rank while letting him keep fighting as himself.""")

n('Airlift', '000043', 'CBC', """Airlift moves the whole group at once across a chasm, up a cliff or out of a closing trap for two actions, which Fly can only do one creature at a time. It can also be an escape when the group is surrounded. Its uses are occasional and often foreseeable, so a scroll is the best way to carry it.""")

n('Aromatic Lure', '022020', 'CDD', """Aromatic Lure can draw an enemy out of position, such as away from a doorway or past Cyrus so that it provokes Reactive Strike, and even a success hampers an enemy caster for a round. It can go into a Spellstrike since it targets Will, and it has no incapacitation trait. The movement lasts only a round and needs a failed save, so it is a narrow use of a rank-4 slot.""")


# ───────────────────────── batch 33: remaining entries, rank 4 ─────────────────────────
n('Channel Arrogance', '320000', 'CDD', """Channel Arrogance's full version takes three actions, so it cannot go into a Spellstrike, and the one-action version that can improves every save by a degree, which leaves little damage and no effect on most results. At full strength it deals fair mental damage and briefly hampers a caster, but fascination ends as soon as anyone attacks the target, and mindless creatures are immune. It does not fit Cyrus's turns.""")

n('Chromatic Armor', '002200', 'CDD', """Chromatic Armor protects someone who fights at the front by dazzling the enemies who strike at them from beside them, and it adds resistances. The resistances are chosen by the dice, so they may not match the damage the enemy deals, and attackers using reach are not affected. It costs two or three actions for an uncertain benefit, so it is rarely the best use of a rank-4 slot.""")

n('Cinder Swarm', '410000', 'BDD', """Cinder Swarm can go into a Spellstrike, and either version does real work. The fire ants deal solid damage with persistent fire and push a failing target in the direction Cyrus chooses, such as into a flank or away from an ally, while the fireflies dazzle the target even on a success and blind it for a round on a failure. Enemies standing beside the target are affected too.

Repeating the effect each round costs the action he needs for recharging his Spellstrike, so he will usually let it lapse after the first round unless the target is worth it. The fireflies' blinding has the incapacitation trait, so it rarely works on enemies of a higher level. It is a good attack for a rank-4 slot.""")

n('Cloud Current', '000002', 'DDD', """Cloud Current speeds long journeys for a group that can already fly, which the group can do only with other magic. It is too narrow a travel aid to be worth a slot or an item.""")

n('Compel True Name', '030003', 'CCD', """Compel True Name can make a powerful named creature, such as a fiend or a fey lord, carry out an order, which can resolve an encounter outright. It needs the creature's true name, which is rarely known, and a successful save gives the target power over Cyrus in return. It is a spell for the occasion when a true name has been found, and a scroll covers that.""")

n('Coral Eruption', '430000', 'CDD', """Coral Eruption damages two groups at once and leaves both areas dangerous to cross for a minute. It takes a whole turn to cast, so it cannot go into a Spellstrike, its damage is moderate for rank 4, and the terrain hampers Cyrus and his allies as well. It suits a caster who stands back more than a magus.""")

n('Crystallized Vapors', '230000', 'CDD', """Crystallized Vapors surrounds Cyrus with difficult terrain that he alone ignores, so enemies trying to close on him or slip away from his reach spend extra movement while inside Aspera's reach, and the emanation lasts the full minute without sustaining. Its ice attack is part of the casting, so the spell can go into a Spellstrike. The ice deals little damage, sustaining for more ice costs the action he needs for recharging, and the terrain also slows any ally who comes to flank with him. It is a narrow choice.""")

n('Detect Creator', '000002', 'DCD', """Detect Creator can lead the group from a destroyed undead to the necromancer or vampire who made it, which is a strong lead in the right investigation. It does nothing else, so a scroll bought for such a hunt is the right way to have it.""")

n('Detect Scrying', '000002', 'CCC', """Detect Scrying tells the group when they are being watched by magic and, against weaker scrying, who is watching. That matters when they are being hunted by a powerful enemy, and not otherwise. A wand used each morning, heightened to rank 6 for a whole day, is the best way to have it.""")

n('Elemental Sense', '000002', 'CCC', """Elemental Sense offers several minor senses, the most useful being the ability to see invisible creatures, which See the Unseen does better from a lower rank. The rest are narrow. The rank-6 version can serve as an all-day sense from a wand, but it is not worth a slot.""")


# ───────────────────────── batch 34: remaining entries, rank 4 ─────────────────────────
n('Enervation', '502000', 'BDD', """Enervation is a line, so it works with Expansive Spellstrike, and from level 12 it is a Fortitude payload for Sprinting Spellstrike, which carries the line along his path through a group. Its damage is persistent, so it keeps working through the turn he spends recharging, and even a successful save leaves a creature taking persistent damage. A failure also drains the target, which costs it Hit Points and weakens its Fortitude for the rest of the day.

It does nothing to undead or constructs, which rules it out against some of the enemies most often fought in groups, and persistent damage can end early on a lucky flat check. Against living enemies it is one of the better lines he can choose, and most of his line spells target Reflex, so it adds a Fortitude option.""")

n('Enhance Senses', '000001', 'DDD', """Enhance Senses gives Cyrus, a human, only low-light vision, which does nothing in true darkness. Darkvision gives him what he actually needs from rank 2, and the spell's other benefit, doubling imprecise senses he does not have, adds nothing. It is useful only for an ally who already sees in dim light.""")

n('False Nature', '000003', 'CBC', """False Nature can make a weapon look like a walking stick, a stolen relic look like a paperweight or a poison look like a remedy, and it even rewrites the memories of those who saw the object before. Because it lasts all day, it covers a whole infiltration or a long journey through hostile territory. It is a planned deception, so a scroll or wand suits it better than a slot.""")

n('Fetch', '000001', 'DDD', """Fetch lets the familiar Cyrus gains at level 9 grab an object or pull a lever across a room in a single action. That is occasionally clever, but Telekinetic Hand and Far-Flung Fetch do most of the same from lower ranks, so it is not worth a rank-4 slot.""")

n('Filter Air', '000200', 'CDD', """Filter Air turns a dangerous poison cloud into a minor one for Cyrus, which matters against enemies or traps that rely on poison gas. It protects only him, it needs a rank-4 slot held for the occasion, and a scroll would have to be in his hand at the moment of exposure, which Aspera does not allow. It is worth preparing only when poison gas is expected.""")

n('Fulminating Impact', '200100', 'CDD', """Fulminating Impact takes two actions to make a single Strike with a small bonus, which is the same cost as a Spellstrike that delivers a whole spell. It has no attack roll or save of its own, so it cannot go into a Spellstrike, and the lasting bonus of 2 damage a Strike is very small for a rank-4 slot. It is a poor trade for a magus.""")

n('Glass Form', '000300', 'CCD', """Glass Form makes Cyrus concealed for up to ten minutes, so every attack against him has a one-in-five chance to miss, and adds useful resistances. Its weakness to bludgeoning is a heavy price, since clubs, hammers, fists and many monsters' slams deal it, and each hit of a relevant type also shortens the spell. It is a good defence against an enemy known to deal piercing or elemental damage, and a poor one otherwise.""")

n('Hop, Skip, Jump', '000030', 'CDD', """Hop, Skip, Jump lets Cyrus attack and then vanish to a safe square at the end of each turn, so enemies who want to strike back must come to him. The destinations have to be chosen in advance, which is hard to plan in a moving fight, and Dimensional Assault and, from level 10, Dimensional Disappearance give him teleports he can aim on the spot. It is rarely the better choice.""")

n('Incarnate Shadow Minuet', '214000', 'CDD', """Incarnate Shadow Minuet makes every enemy in a large area off-guard even on a successful save, which turns on Laughing Shadow's extra damage and helps every ally's attacks for a round. It takes a whole turn to cast, though, and when it ends it surrounds Cyrus with magical darkness that he cannot see through without darkvision, which spoils his own fighting and his allies' for a minute. That drawback outweighs the benefit.""")

n('It Is Written', '000300', 'DDD', """It Is Written requires a Mythic Point, which only a mythic character has, and Cyrus is not one. It has no place in his spellbook.""")


# ───────────────────────── batch 35: remaining entries, rank 4 ─────────────────────────
n('Living Terrain', '333000', 'BDD', """Living Terrain rolls through a group of enemies and leaves each of them clumsy even on a successful save, which lowers their AC and Reflex, and knocks down those that fail. Prone enemies are off-guard to everyone, turn on Laughing Shadow's extra damage and provoke Reactive Strike when they Stand within his reach. The first pass comes with the casting, so two actions do useful work even if he never sustains it.

It cannot go into a Spellstrike, since it starts in an empty space, and sweeping it again each round costs the action he needs for recharging. It is a good control spell for the first round of a fight against a group on open ground.""")

n('Magic Mailbox', '000003', 'CCC', """Magic Mailbox lets the group exchange letters, reports and supplies with a patron, a contact or a base at any distance on the same plane, once each time the containers are opened and closed. For a negotiator managing relationships far from home it is a reliable channel that Sending cannot match for documents. It takes an hour to set up and lasts a day, so a wand is the natural way to keep it running.""")

n('Magnetize', '000300', 'CDD', """Magnetize protects the group by drawing metal attacks onto one well-armoured creature, which could be Cyrus himself, standing at the front in lattice armour, or an ally who is built to take hits. It does nothing against claws, spells or non-metal weapons, and it costs two actions in the fight. It is a defensive option for a fight against armed enemies with bows and blades, but a narrow one.""")

n('Mirage', '000003', 'CCC', """Mirage can hide a camp in a thicket that is not there, disguise a path or make a ford look like deep water. It lasts all day and covers a large area, which suits concealing the group's rest or misleading pursuers. Since it takes ten minutes, it belongs to planning, so a scroll or wand is the right way to carry it.""")

n('Misty Memory', '000003', 'CBD', """Misty Memory shows what happened at a scene during the last day, such as who came to a well, a fountain or a riverbank and what they did, which can reveal a crime or a meeting. It needs water at the scene and shows no faces or writing, so it often tells the group how many and what kind of people were there rather than who. It is an investigation tool for a scroll.""")

n('Ocular Overload', '002200', 'CCB', """Ocular Overload can blind an attacker just as it strikes at Cyrus, which makes the attack and the rest of that creature's turn much less likely to succeed, and even a success dazzles it. It works once a day and costs his reaction when it does, and it is best saved for the most dangerous enemy's first big attack. Since it is cast in the morning and lasts a day, a wand is the natural way to have it.""")

n('Pest Swarm', '303000', 'CDD', """Pest Swarm affects only enemies and gives two effects for one casting, damage when it arrives and a debuff when it leaves, such as sickened 2 from the cockroaches or prone from the rats. Its damage is modest for rank 4 and its area is small, and it takes a whole turn to cast, so it cannot go into a Spellstrike. For a magus who builds his turns around Spellstrike it is a poor trade.""")

n('Phantasmal Killer', '304000', 'ADD', """Phantasmal Killer deals solid mental damage for its rank and leaves the target frightened even on a successful save, so the slot is never wasted on a living enemy that can feel fear. Through a Spellstrike it adds that damage to the Strike and makes the target easier for everyone to hit and to affect with further spells.

Its critical failure is where it differs from Vision of Death. The target must succeed at a Fortitude save or die, which can end a fight against an enemy well below his level, but that part has the incapacitation trait, and a target that survives takes 12d6 rather than the 16d6 Vision of Death would deal. It also lacks Vision of Death's clause that kills a target reduced to 0 Hit Points. That makes it the stronger choice against weaker enemies and the weaker one against a powerful foe.

Mindless creatures and anything immune to mental or fear effects ignore it.""")

n('Ravenous Portal', '010002', 'CCD', """Ravenous Portal turns a door behind the group into a guard that attacks anyone who follows, which can cover a retreat or protect a camp's entrance for an hour. The mimic cannot move, so enemies can choose another way in, and it is a planned defence rather than something for a fight in progress. A scroll covers it.""")

n('Reflective Scales', '100200', 'CDD', """Reflective Scales gives a modest resistance to one element for a minute, which Resist Energy gives for longer from a lower rank. The explosion only becomes worthwhile after he has absorbed a great deal of damage, costs two actions, and hits his allies within 20 feet. It is a narrow use of a rank-4 slot.""")


# ───────────────────────── batch 36: remaining entries, rank 4 ─────────────────────────
n('Resilient Sphere', '040300', 'CCC', """Resilient Sphere can take an enemy out of a fight until it breaks free, or shelter an ally from everything around them, and it can go into a Spellstrike since it uses a Reflex save. At rank 4 it works as Containment does. It gains nothing from a higher slot, though, so its 40 Hit Points soon become easy for strong enemies to break, and it cannot hold anything larger than Large. Containment does the same job and keeps pace with his slots.""")

n('Rigid Form', '000200', 'CDD', """Rigid Form protects Cyrus from being turned into a toad, a statue or anything else by an enemy caster, which is a fight-ending threat when it comes. It costs his reaction when it works, and it matters only against an enemy known to use such spells. It is worth a slot on that day and not otherwise.""")

n('Rope Trick', '000003', 'CBB', """Rope Trick gives the whole group a safe place to rest in a dungeon or in hostile country, out of reach of wandering monsters and hidden from sight. The rope itself shows where they are to anyone who finds it, so it works best somewhere enemies are unlikely to look. It is cast at the end of a day, so a scroll or wand is the right way to carry it.""")

n('Shadow Strike', '400010', 'DDD', """Shadow Strike takes three actions, so it cannot go into a Spellstrike and uses his spell attack modifier rather than Aspera's. Its void damage does nothing to undead or constructs, and pulling a target toward a reach fighter is rarely what he wants. A Spellstrike with an attack spell does more for two actions.""")

n('Sliding Blocks', '010002', 'CCD', """Sliding Blocks builds steps, bridges, barricades or a raised platform out of floating stone, and moves them as the situation changes. It is a flexible answer to an obstacle outside a fight, but it is slow to set up and to move, and in a fight the sustaining costs the action he needs for recharging. A scroll covers it.""")

n('Soft Landing', '000102', 'CCD', """Soft Landing saves a whole group from a long fall, such as a collapsing bridge or a fall from a flying mount, as long as Cyrus has the actions to cast it while falling. Gentle Landing is a reaction from rank 1 and protects several creatures, which covers most falls more cheaply. Soft Landing is a backup for very large groups or heavy objects.""")

n('Stifling Stillness', '242000', 'BDD', """Stifling Stillness costs every breathing creature in a large area an action each turn for as long as it stays there, along with poison damage and fatigue, unless it holds its breath. Holding its breath is no escape for a spellcaster, since speaking uses up its air, and a creature that attacks loses air quickly. With difficult terrain slowing their exit, enemies caught in it lose much of their next turn or two.

It affects allies the same way, the burst is too large for Expansive Spellstrike, and creatures that do not breathe, such as undead and constructs, ignore it. Cast at a group before the two sides meet, it is a strong control spell for two actions and no upkeep.""")

n('Sudden Swarm', '200000', 'DDD', """Sudden Swarm turns the familiar Cyrus gains at level 9 into a weak area attacker that he must sustain every round, costing the action he needs for recharging his Spellstrike. Its damage is low for rank 4, and it puts the familiar in the middle of the fight. It is not worth a slot.""")

n("Trickster's Feathers", '000003', 'DDD', """Trickster's Feathers requires a Mythic Point to cast, which only a mythic character has, and Cyrus is not one. Illusory Disguise provides his disguises instead.""")

n('Umbral Graft', '000201', 'DDD', """Umbral Graft could strip a buff from an enemy and turn it to his side's advantage, but it depends on a Thievery check to Steal within reach during a fight, picks the spell at random, and many enemies have no such spells on them. It is too uncertain to be worth a slot.""")


# ───────────────────────── batch 37: remaining entries, rank 4 to 5 ─────────────────────────
n('Variable Gravity', '000110', 'CCD', """Variable Gravity helps Cyrus leap a chasm or survive a fall in low gravity, or stand firm against an enemy that shoves and trips in high gravity. The high-gravity setting makes him encumbered, which slows him and makes him clumsy, so it costs more than it gives in most fights. It is an occasional tool for difficult terrain that a scroll covers.""")

n("Ymeri's Mark", '303002', 'BDD', """Ymeri's Mark does something on any result but a critical success. It can go into a Spellstrike as a Fortitude payload, the target is fatigued at once, lowering its AC and saves by 1 for the rest of the fight, and later in the fight Cyrus can spend one action to detonate the mark and burn the target and everything around it. If the target fails its save, the mark also lets him track it for a week, which suits an enemy who is expected to escape.

The explosion's damage is modest for rank 4 and catches allies standing beside the target, so he chooses the moment to detonate with care. It is a good all-round payload for a rank-4 slot.""")

n("Bandit's Doom", '100001', 'CCD', """Bandit's Doom protects one valuable possession, such as Aspera, a relic or a document, from theft for a month, and punishes the thief severely. It works only once and only against someone taking the item, not against an enemy who simply attacks, so it is protection against a particular worry rather than a regular need. A scroll cast during downtime covers it.""")

n('Belittling Boast', '003000', 'CDD', """Belittling Boast can frighten every enemy around Cyrus with one check, which would be a strong group debuff for a character built around Intimidation. Cyrus is not: his Charisma is low and Intimidation is not one of the skills he raises, so the check will often fail against enemies of his level. It is a poor use of a rank-5 slot for him.""")

n('Black Tentacles', '242000', 'BDD', """Black Tentacles can hold a whole group in place for the length of a fight with no upkeep. A grabbed enemy is off-guard to everyone, which turns on Laughing Shadow's extra damage, cannot move away, and has to spend actions escaping, while new tentacles keep grabbing anyone who stays in the area. The checks use his spell attack modifier against Fortitude, which suits enemies that rely on agility.

It takes a whole turn, so it cannot go into a Spellstrike, and it grabs his allies as readily as his enemies, so it belongs in the first round against a group that has not yet closed with his side. Cast at the right moment it can decide a fight.""")

n('Bottle Memory', '000003', 'CCD', """Bottle Memory lets Cyrus take a witness's memory of an event and experience it himself, or show it to someone else, which can settle a dispute or uncover a crime. It also removes the memory from the target, which can protect a secret or conceal what the group has done. It is a tool for investigation and intrigue, best carried as a scroll.""")

n('Brimstone Rain', '520000', 'CDD', """Brimstone Rain deals heavy damage across a large area and keeps hurting and slowing anyone who stays in it. It takes a whole turn to cast, so it cannot go into a Spellstrike, and Fireball heightened to rank 5 deals more immediate damage for two actions. Its lingering effects affect allies who enter the area too. It is a choice only for a fight where enemies are expected to stay in one place.""")

n('Calcium Rain', '520000', 'BDD', """Calcium Rain matches heightened Fireball's damage once the bleed is counted, over an even larger area, and its piercing damage avoids the fire resistance that so often blunts Fireball. The burst is far too large for Expansive Spellstrike without catching Cyrus and his allies, and its range is short for such a large area, so it is cast directly at a group before the two sides meet. Undead and constructs ignore the bleed.""")

n('Chromatic Wall', '030000', 'CCD', """Chromatic Wall blocks sight across a large stretch and damages anything that passes through it, which can divide a battle or cover a retreat. Its effect depends on a die roll, so Cyrus cannot be sure it will stop the attacks the enemy relies on, and creatures can still walk through it. Wall of Stone and Wall of Ice block movement outright from the same rank, so this is the weaker choice.""")

n('Cone of Cold', '600000', 'BDD', """Cone of Cold deals heavy cold damage across a very long cone, and through Expansive Spellstrike the cone starts beside his target and can be aimed away from his allies to cover most of a battlefield. It deals slightly more damage than Howling Blizzard, which replaced it in the remaster, but has no difficult terrain and no burst option. It offers nothing but damage, and cold is sometimes resisted, but against a group it is a sound choice for a rank-5 slot.""")


# ───────────────────────── batch 38: remaining entries, rank 5 ─────────────────────────
n('Desperate Repair', '000100', 'DDD', """Desperate Repair saves an ally's valuable shield from destruction, which matters for an ally who has invested in a sturdy magic shield. It costs Cyrus his reaction and a rank-5 slot held for the purpose, and he carries no shield himself. It is not worth a slot.""")

n('Diadem of Divine Radiance', '302000', 'DDD', """Diadem of Divine Radiance requires a Mythic Point, which only a mythic character has, and Cyrus is not one. Even with one, its attacks cost the action he needs for recharging his Spellstrike. It has no place in his spellbook.""")

n('Elemental Form', '200030', 'DDD', """Elemental Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its fixed attack bonus falls behind his own, and the air form's flight is available to him without giving up his fighting through Fly. It has no place in his plan.""")

n('Ember Doppelgänger', '300000', 'CDD', """Ember Doppelgänger gives Cyrus a mobile fire blast every round and a decoy that enemies may attack instead of him. It takes a whole turn to cast and an action every round to keep, which is the action he needs for recharging his Spellstrike, and its damage is moderate for rank 5. It suits a caster who stands back rather than a magus.""")

n('Engrave Memory', '000002', 'DDD', """Engrave Memory passes a detailed memory to someone else, such as the layout of a building or a conversation overheard, which could brief an ally or a contact. A written report does most of the same, so it is not worth a slot or an item.""")

n('Entwined Roots', '000400', 'BBB', """Entwined Roots protects the whole group at once for ten minutes against two of the commonest damage types, which adds up to a great deal of prevented damage over a fight. It takes a minute to cast, so it has to be used before a fight the group can see coming, such as before opening a door or springing an ambush. That makes a scroll or wand as good as a slot, and it is worth carrying in one form or another.""")

n('False Vision', '000002', 'CCC', """False Vision hides a camp, a hideout or a meeting from enemies who spy with magic, and can feed them a false scene. That matters only when the group knows it is being watched, and then a scroll or wand used for the day is enough.""")

n("Fire's Pathway", '000002', 'CCD', """Fire's Pathway lets Cyrus travel or escape alone through large fires, which depends on suitable fires being where he needs them. It cannot bring his allies, so it does not help the group travel. A scroll for a planned solo journey is the most it deserves.""")

n('Flame Dancer', '000100', 'DDD', """Flame Dancer improves only unarmed attacks, which Cyrus does not use, and helps only an ally who fights unarmed. It is not worth a slot.""")

n('Flames of Ego', '040000', 'BDD', """Flames of Ego costs its target an action even on a successful save, and on a failure it costs an action every turn for a minute, which works much like slowing the enemy. It has no incapacitation trait and can go into a Spellstrike, since it targets Will. Cyrus's own Strike counts as hostile, so the target can still fight him, but the lost action each turn remains. It is a good single-target control spell, especially against a creature with a weak Will.""")


# ───────────────────────── batch 39: remaining entries, rank 5 ─────────────────────────
n('Flammable Fumes', '400000', 'DDD', """Flammable Fumes takes a whole turn to lay and another action to ignite, although Cyrus can set it off himself with a Spellstrike carrying Ignition into an enemy inside it. The poison before detonation is light, and Fireball heightened to rank 5 deals the same blast for two actions with no waiting. Its only advantage is as a trap laid before enemies arrive, which is too rare to justify a slot.""")

n("Horizon's Veil", '040000', 'BDD', """Horizon's Veil turns an area into a trap that costs enemies actions every turn they stay in it, with difficult terrain to keep them there and a penalty to archers shooting through it. It lasts a minute with no upkeep. It takes a whole turn, so it cannot go into a Spellstrike, and it slows allies who end their turns in it as well, so it is cast at a group before the two sides meet. Like the other strong area control spells, it is worth that first-round turn against a group.""")

n('Instant Minefield', '310000', 'CCD', """Instant Minefield is best laid before a fight, across a doorway, a stair or the approach to a camp, where enemies who rush in take damage and learn to move carefully. In a fight already under way it costs a whole turn, enemies can see that something has been placed, and the mines only work if they are walked into. Because it lasts ten minutes, a scroll used while preparing a defence is the right way to have it.""")

n('Mantle of the Frozen Heart', '100200', 'CDD', """Mantle of the Frozen Heart is a morph rather than a battle form, so Cyrus keeps Aspera and Spellstrike. Its useful options for him are cold resistance and the retaliation against enemies who hit him from beside him, and enemies with reach avoid the retaliation altogether. The speed bonus is a status bonus that overlaps Laughing Shadow's, and the claws need hands he uses for Aspera. It is a narrow use of a rank-5 slot.""")

n('Mantle of the Magma Heart', '100300', 'CDD', """Mantle of the Magma Heart can make Cyrus Large, which gives Aspera 15 feet of reach and widens the area of his Reactive Strike, and add fire damage against enemies who hit him from beside him. That is what Enlarge does from a lower slot, and Enlarge heightened to rank 4 does more, so the mantle adds only its second option for a rank-5 slot. It is rarely the better choice.""")

n('Mantle of the Melting Heart', '000300', 'CDD', """Mantle of the Melting Heart's most valuable option is a minute of immunity to poison and disease, which can protect Cyrus completely against an enemy that relies on venom. The others are minor for him, since he fights with Aspera rather than his fists. It is worth a slot only against such an enemy.""")

n('Mantle of the Unwavering Heart', '002200', 'CDD', """Mantle of the Unwavering Heart can make Cyrus Large, giving Aspera 15 feet of reach, and surround him with a scent that sickens every creature within 15 feet with no save. Sickened lowers attacks, AC and saves, but the aura affects allies in it too, which rules it out when allies fight beside him. Its other options are minor at rank 5. It is a narrow choice.""")

n('Searing Rain', '500000', 'CDD', """Searing Rain deals solid damage over a large area, but it takes a whole turn to cast, so it cannot go into a Spellstrike, and the steam that follows conceals the enemies from Cyrus and his allies as much as the reverse. Fireball heightened to rank 5 deals as much for two actions without the cloud. It is rarely the better choice.""")

n('Secret Chest', '000002', 'CCC', """Secret Chest keeps valuables, evidence or spare equipment out of reach of thieves and searches, and brings them back on demand. It must be recalled before his next preparations or recast to keep it, so it suits a short period of danger, such as a stay in an enemy's house. A scroll or wand covers that.""")

n('Shadow Walk', '000003', 'CCC', """Shadow Walk moves the whole group about twenty times faster than normal travel, which can turn a week's journey into a day. It carries the risk of encounters on the Shadow Plane and an imprecise arrival. Umbral Journey does the same slightly faster and for one more traveller, so this legacy version is a fallback, carried as a scroll or wand for a long journey.""")


# ───────────────────────── batch 40: remaining entries, rank 5 to 6 ─────────────────────────
n('Shock and Awe', '045000', 'ACD', """Shock and Awe affects only enemies, across an area large enough to cover a whole battlefield, and it frightens them even on a successful save. Those that fail also lose an action to being stunned, and stay frightened 2 into the next round, which lowers their AC, attacks and saves for every ally. It has no incapacitation trait, so it works on powerful enemies too.

It takes a whole turn, so it cannot go into a Spellstrike, and creatures immune to fear, mental effects or illusions ignore it, which rules out mindless undead and constructs. Against a large group of thinking enemies it is one of the strongest openings he can choose at rank 5, and since it needs no careful placement around allies, a scroll is a good way to have it too.""")

n('Temporary Glyph', '200000', 'DDD', """Temporary Glyph spends two slots and a whole turn to place a spell where an enemy may or may not step in the next minute. Glyph of Warding does the same job for longer when there is time to prepare, and in a fight a Spellstrike delivers the stored spell directly for fewer actions. It is not worth the cost.""")

n('Transmute Rock and Mud', '230002', 'CCD', """Transmute Rock and Mud reshapes a battlefield or a fortification: it can collapse a cave ceiling onto enemies, turn a stone floor into a bog, or open a way through a rock wall. Its effects in a fight are slow to set up and affect both sides, so it is better suited to sieges and obstacles. A scroll covers those.""")

n('Twist Reality', '000003', 'CBC', """Twist Reality makes a single guard see Cyrus as his own captain, see a locked door as a blank wall or see a captive as a stranger, and because the image exists only in the target's mind, no one else can expose it by touching it. It has the subtle trait, so the casting itself goes unnoticed. It suits the infiltrations he plans, and since they are planned, a scroll serves better than a slot.""")

n('Unravel Existence', '402000', 'CDD', """Unravel Existence deals heavy repeated force damage over a large area, and is especially effective against extraplanar creatures. It takes a whole turn to cast and an action every round to keep, which is the action Cyrus needs for recharging his Spellstrike, and the area harms his allies as well. It suits a caster who stands back rather than a magus.""")

n('Wisdom of the Winds', '000003', 'CCC', """Wisdom of the Winds gives a stalled investigation a push, pointing the group toward a place or a course of action it had not considered. The guidance is chosen by the spirits rather than asked for, so it may not answer the question in hand. As a tool for the moments when the group is stuck, it suits a scroll or wand.""")

n('Baleful Polymorph', '030000', 'BDD', """Baleful Polymorph works as Cursed Metamorphosis does: it removes an enemy from the fight for up to a minute on a failed save and still sickens it on a success, and it can go into a Spellstrike as a Fortitude payload. The incapacitation trait makes it much less reliable against enemies of more than twice its rank. Unlike Cursed Metamorphosis, it is not a curse, so spells that remove curses do not end it.""")

n('Boots on the Ground', '000001', 'DDD', """Boots on the Ground is built for battles between armies, where it makes a force look larger than it is. In the fights and negotiations Cyrus usually faces, an illusory regiment has little use, so it is not worth a slot or an item.""")

n('Catch Your Name', '000001', 'DDD', """Catch Your Name requires Cyrus to know his own true name, which is not something his story provides, and it only matters if an enemy knows it too. It has no use for him otherwise.""")

n('Daemon Form', '200000', 'DDD', """Daemon Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its fixed attack bonus falls behind his own at the levels he could cast it, and its weakness to holy damage is a liability. It has no place in his plan.""")


# ───────────────────────── batch 41: remaining entries, rank 6 ─────────────────────────
n('Demon Form', '200000', 'DDD', """Demon Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its fixed attack bonus falls behind his own at the levels he could cast it, and its weaknesses are a liability. It has no place in his plan.""")

n('Devil Form', '200000', 'DDD', """Devil Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its resistances are welcome, but its fixed attack bonus falls behind his own and he loses everything his fighting relies on. It has no place in his plan.""")

n('Doom Mark', '202000', 'CDD', """Doom Mark's first attack is part of the casting, so it can go into a Spellstrike, and the mark weakens the target's attacks and spells for the rest of the minute. The void damage is low for rank 6 and does nothing to undead or constructs, marking further enemies costs the action he needs for recharging, and the penalties are small. It is a modest use of a rank-6 slot.""")

n('Dragon Form', '300030', 'DDD', """Dragon Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its flight and breath weapon are impressive, but Fly gives him flight while keeping his own fighting, and his own attacks outclass the form's at the levels he could cast it. It has no place in his plan.""")

n('Earth and Sky', '640020', 'SAB', """Earth and Sky throws every creature around Cyrus up to 100 feet into the air, and anything without the means to fly or arrest its fall takes heavy falling damage and lands prone, even on a successful save. Against a group surrounding him that is a devastating amount of damage for two actions, and it suits a turn in which he has teleported into the middle of a group with Dimensional Assault.

It affects allies within 20 feet just as hard, so it can only be used when they are clear of him, and it leaves him high above the fight until he drifts down or teleports back with Dimensional Assault.

Its damage is well above what other spells of its rank deal, so Alex should be asked whether he allows it as written, or would prefer to raise its rank, for example to 7, to match its power.""")

n('Elemental Confluence', '311000', 'DDD', """Elemental Confluence is not a minion spell, but its cost is the same for Cyrus: a whole turn to cast and an action every round to direct it, which is the action he needs for recharging his Spellstrike. Each round's damage is modest for rank 6, and its concealment hampers his own side. It suits a caster who stands back rather than a magus.""")

n('Flesh to Stone', '040000', 'BDD', """Flesh to Stone works as Petrify does: it slows its target even on a successful save and, on a failure, threatens to turn it to stone over a few rounds, while costing it actions throughout. It targets Fortitude and can go into a Spellstrike. The incapacitation trait on the later saves makes petrification unlikely against an enemy of more than twice its rank, and unlike Petrify it affects only creatures of flesh.""")

n('Halcyon Infusion', '000101', 'DDD', """Halcyon Infusion can only target a creature of lower level than Cyrus, which rules out his allies, who share his level. It could arm a hireling or a ward with a useful spell, at the cost of a rank-6 slot and a low slot held empty each day. It has little use for him.""")

n('Incarnate Wild Rose', '444000', 'BDD', """Incarnate Wild Rose affects only enemies on its arrival, across a very large area, and holds those that fail their Reflex save in its vines until the end of Cyrus's next turn. A grabbed enemy is off-guard, so his next Spellstrike gains Laughing Shadow's extra damage, and it cannot move away. When the rose departs, its pollen leaves a group enfeebled 2, which cuts their attacks and damage for a minute on a failed save.

It takes a whole turn to cast, so it cannot go into a Spellstrike, and the pollen burst catches any allies placed in it. Against a large group of enemies it is a strong opening for a rank-6 slot.""")

n("Patron's Protector", '200030', 'DDD', """Patron's Protector turns the familiar Cyrus gains at level 9 into a bodyguard, but it takes a whole turn to cast and an action every round to keep, which is the action he needs for recharging his Spellstrike. Its attack pushes enemies out of his reach, which works against him. It is not worth a slot.""")


# ───────────────────────── batch 42: remaining entries, rank 6 to 7 ─────────────────────────
n('Personal Ocean', '000200', 'DCD', """Personal Ocean applies the rules of fighting underwater to Cyrus. Enemies take a −2 penalty with bludgeoning and slashing attacks against him, and he gains resistance 5 to acid and fire, but his own slashing Strikes with Aspera take the same −2 penalty and he cannot cast fire spells such as Ignition. Because the spell gives him a swim Speed, he is not off-guard while it lasts.

Its best use is crossing a burning building or fighting through fire, where it protects him and puts out the flames he walks through. That is too rare to justify a rank-6 slot, but a scroll is worth carrying when such a place is expected.""")

n('Seize Identity', '201003', 'DDD', """Seize Identity requires a Mythic Point, which only a mythic character has, and Cyrus is not one. It has no place in his spellbook, however well it would suit an infiltration.""")

n("Siege Weapon's Blessing", '000100', 'DDD', """Siege Weapon's Blessing helps only a crew working a siege engine in a battle between armies. The group is unlikely to fight that way, so it is not worth a slot or an item.""")

n('Skeleton Army', '500000', 'CDD', """Skeleton Army is not a minion that needs commanding: it strikes enemies twice over two turns, affecting only enemies in large areas, so it can be dropped into a melee without harming allies. Its damage is modest for rank 6 and it adds almost nothing else, and it takes a whole turn to cast, so it cannot go into a Spellstrike. It is a reasonable area spell for a magus only when allies are mixed in with the enemies.""")

n('Tentacular Innervation', '022000', 'DDD', """Tentacular Innervation depends on an unarmed Strike, which Cyrus makes with far less accuracy and damage than a Strike with Aspera, and it cannot go into a Spellstrike. The tether it creates is useful in principle, but Tether and Restraining Chains do the same from lower slots without giving up his weapon.""")

n('True Seeing', '000004', 'CBC', """True Seeing lets Cyrus see through disguises, illusory walls and shapechanged creatures, which matters greatly against an impostor or an enemy who hides behind illusions. Truesight does the same in the remaster and states clearly which effects it covers, so this legacy version is the less certain of the two. A scroll used when deception is expected is the right way to have it.""")

n('Corrosive Body', '100300', 'CDD', """Corrosive Body punishes every enemy that strikes Cyrus from beside him with an ordinary weapon or its body, and turns that damage into temporary Hit Points for him, so it suits a fight against brutes that close to melee. It is not a battle form, so he keeps Aspera and Spellstrike. The retaliation damage is small for rank 7, enemies with reach avoid it entirely, and its other benefits apply to acid spells and unarmed attacks he rarely uses. It is a narrow defensive choice.""")

n('Dancing Fountain', '320020', 'CDD', """Dancing Fountain offers damage, forced movement or concealment each round, but it takes a whole turn to cast and an action every round to keep, which is the action Cyrus needs for recharging his Spellstrike. Its damage is low for rank 7 and its displays alternate whether he wants them to or not. It suits a caster who stands back rather than a magus.""")

n('Diabolical Mantle', '000301', 'CDD', """Diabolical Mantle makes Cyrus immune to fire and gives him some resistance to weapons and poison, plus a free Translocate, which suits a fight against fire-using enemies. Its physical resistance is small at rank 7, and its weakness to holy damage and the unholy trait on his attacks can work against him alongside holy allies and their effects. It is a narrow choice.""")

n('Final Fate of The Locust Host', '304000', 'DDD', """Final Fate of the Locust Host requires a Mythic Point, which only a mythic character has, and Cyrus is not one. It has no place in his spellbook.""")


# ───────────────────────── batch 43: remaining entries, rank 7 to 8 ─────────────────────────
n('Force Cage', '040000', 'BDD', """Force Cage works as Lifewood Cage does: it can lock a group of enemies out of a fight for as long as Cyrus keeps it up, while spells and breath weapons still pass through the bars, so allies can attack the prisoners with magic. It takes a whole turn, cannot go into a Spellstrike, and needs an action every round to sustain. Unlike Lifewood Cage, its bars resist dispelling and have no weakness to void damage, but any disintegrate destroys them.""")

n('Inexhaustible Cynicism', '242000', 'ACD', """Inexhaustible Cynicism forces up to five enemies to choose every turn between wasting an action and taking heavy mental damage, and it does so for a round even on a successful save. On a failure that choice lasts a minute, and the enemies also stop helping or healing each other. It has no incapacitation trait, so it works on powerful enemies as well.

It reaches only 30 feet, so it is cast directly rather than through a Spellstrike, which would affect only the Strike's target. Creatures immune to mental or emotion effects ignore it. Against a group of thinking enemies it is one of the best uses of a rank-7 slot.""")

n('Infinitesimal Collapse Field', '042000', 'BDD', """Infinitesimal Collapse Field surrounds Cyrus with an aura that affects only enemies and moves with him, leaving every enemy that fights near him encumbered even on a successful save, which makes it clumsy and slower, and slowed on a failure. For a fighter who stands among his enemies, that lowers their AC and costs many of them an action every turn.

It takes a whole turn to cast and an action every round to keep, which is the action he needs for recharging his Spellstrike, so it halves how often he can Spellstrike. Against a large group pressing in on him the trade is worth making.""")

n('Pollen Pods', '402001', 'BCD', """Pollen Pods can be set off by striking a bulb, which has AC 5, so Cyrus can plant a bulb in an empty square among his enemies and burst it with a single Strike from Aspera, catching everything within 15 feet. With four bulbs, that is several turns of area damage for one two-action casting, and the bulbs also guard a camp for twelve hours.

The bursts affect allies in their area, so he must choose where and when to trigger them, and creatures immune to poison are unaffected. It is a versatile choice for a rank-7 slot.""")

n('Shadow Form', '000300', 'CDD', """Shadow Form protects Cyrus well against beasts and other creatures whose attacks are not magical, and lets him slip through narrow gaps. Many enemies at the levels he can cast it have magical weapons or attacks, which ignore the resistance, and its weakness to light is a real risk. It is a narrow defensive choice.""")

n('All is One, One is All', '000330', 'CCD', """All is One, One is All can save a dying ally by sharing out the group's Hit Points and swap allies into better positions, all at once. It heals no one overall and takes a whole turn, so it is an emergency measure for a fight that has gone wrong. A scroll for that emergency is the best way to carry it.""")

n('Amalgamizing Leap', '030030', 'CDD', """Amalgamizing Leap can take an enemy out of the fight for a round while giving Cyrus temporary Hit Points and extra reach, and the absorbed creature cannot be helped by its allies. The incapacitation trait makes it unreliable against enemies of more than twice its rank, a critical success simply teleports him away, and the target returns a round later. It is a narrow choice for a rank-8 slot.""")

n('Antimagic Field', '000002', 'DDD', """Antimagic Field shuts down Cyrus's own spells, Spellstrike, Arcane Cascade and the runes on Aspera along with the enemy's magic, because it surrounds him. It could stop a spellcaster standing beside him, but it leaves him fighting with a plain polearm. It works against everything his fighting depends on.""")

n('Burning Blossoms', '320000', 'CDD', """Burning Blossoms lures enemies into a burning area and keeps them there, which can pull a group away from Cyrus's allies. It takes a whole turn to cast, its damage is modest for rank 8, and fascination ends as soon as anyone attacks a fascinated enemy, which his allies will do. It suits a caster who stands back rather than a magus.""")

n('Clockwork Devotion', '500000', 'CDD', """Clockwork Devotion is not a minion that needs commanding: it strikes twice over two turns. The arrival affects only enemies, but the departing explosion catches everything in a large area, allies included, so the soldiers must be placed away from his side. Its damage is moderate for rank 8, and it takes a whole turn to cast, so it cannot go into a Spellstrike.""")


# ───────────────────────── batch 44: remaining entries, rank 8 to 9 ─────────────────────────
n('Earthbreaker Stride', '000014', 'CBC', """Earthbreaker Stride lets Cyrus dig a tunnel under a wall, into a vault or around a guarded gate, and his allies can follow him through it. It is a strong infiltration and escape tool, limited by the depth and the hour it lasts, and it does nothing in a fight. Since it is cast as part of a plan, a scroll is the right way to have it.""")

n('Maze', '060000', 'ACC', """Maze works as Quandary does: it removes one enemy from a fight with no saving throw, and it usually takes the enemy several rounds to find its way out against his spell DC, during which his allies deal with everything else. Keeping it going costs the action he would use to recharge his Spellstrike each round, and the enemy returns unharmed, so it is a way of dividing a fight rather than winning it. The only difference from Quandary is the skills the prisoner can use to escape.""")

n('Monstrosity Form', '400030', 'DDD', """Monstrosity Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its attacks are strong, but at the levels he could cast it his own attack bonus matches or exceeds the form's, and he loses everything his fighting relies on. It has no place in his plan.""")

n('Part the Mists To Paradise', '000403', 'DDD', """Part the Mists to Paradise requires a Mythic Point, which only a mythic character has, and Cyrus is not one. It has no place in his spellbook.""")

n('Scintillating Pattern', '043000', 'BDD', """Scintillating Pattern works as Confusing Colors does: a cloud that dazzles widely and confuses or stuns those that fail their saves. It needs sustaining and has the incapacitation trait, so it is a spell for crowds of lesser enemies rather than a powerful foe. Unlike Confusing Colors, it lacks the subtle trait, so anyone watching can tell he cast it.""")

n('Stars of Another Sky', '340000', 'CDD', """Stars of Another Sky lifts creatures out of the fight and drops them when their fascination ends, which can take a whole group out of reach for a time. It affects allies in the area too, works only outdoors, takes a whole turn and needs an action each round, and a creature lifted out of Aspera's reach is one he cannot attack. It is a narrow choice for a rank-8 slot.""")

n('Summon Elemental Herald', '620000', 'ACD', """Summon Elemental Herald deals heavy damage twice, to enemies only, across areas large enough to cover a whole battlefield, so it can be used while his allies are in the thick of the fight. Each herald adds a useful second effect, such as the air herald knocking a line of enemies prone or the wood herald slowing them, and the choice of element lets him avoid resistances or exploit weaknesses.

It takes a whole turn, so it cannot go into a Spellstrike, but against a group of enemies few spells at rank 8 do as much damage without risk to his allies.""")

n('Summon Irii', '005500', 'ACD', """Summon Irii shifts a whole round of luck toward Cyrus's side. While the fate is present his allies cannot roll badly, and when it departs, every enemy nearby that fails its save cannot roll well, which for a round makes their attacks unlikely to hit and their saves likely to fail, a perfect moment for his allies' strongest spells and his own Spellstrike. The fortune does the same for damage and saves in a different form.

It takes a whole turn and the departing effect needs a failed Will save, but it affects only enemies and has no incapacitation trait. Against a dangerous group it is one of the strongest things he can do with a rank-8 slot.""")

n('Beseech Arcanotheign', '600200', 'DDD', """Beseech Arcanotheign requires a Mythic Point, which only a mythic character has, and Cyrus is not one. It has no place in his spellbook.""")

n('Disjunction', '002002', 'CCD', """Disjunction can strip an enemy of a crucial item, such as a staff, a weapon or a protective ring, for the rest of the fight and a week beyond, or destroy a cursed or dangerous object outright. It depends on a counteract check, and the item is usually worth more to the group intact as loot. It is a narrow use of a rank-9 slot, best kept as a scroll for an enemy that depends on one item.""")


# ───────────────────────── batch 45: remaining entries, rank 9 to 10 ─────────────────────────
n('Metamorphosis', '400030', 'DDD', """Metamorphosis is a series of battle forms, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. The forms it offers come from spells he would not otherwise prepare, and at rank 9 his own fighting is far stronger than any of them. It has no place in his plan.""")

n('Meteor Swarm', '620000', 'CDD', """Meteor Swarm works as Falling Stars does: four huge bursts that cover a whole battlefield, which cannot go into a Spellstrike and are too large to use near allies, so it is a spell for open battle cast from a distance. Its explosions always deal fire damage, where Falling Stars lets him choose among four types, and fire is the damage most often resisted. That makes it the weaker of the two.""")

n('Pierce the Sky', '400000', 'BDD', """Pierce the Sky deals very heavy damage to up to three enemies at once, and even a miss deals half, so it is reliable for an attack spell. It takes three actions, so it cannot go into a Spellstrike and uses his spell attack modifier rather than Aspera's, which by rank 9 is at master proficiency. The lines of hazardous terrain it leaves can hamper his allies' movement. Against two or three dangerous enemies at range it is a strong use of a turn.""")

n('Proliferating Eyes', '000004', 'CBC', """Proliferating Eyes can turn a single handshake into surveillance of a whole household or court: an eye placed on a messenger or a servant spreads to everyone they touch, and Cyrus can watch any of them for eight hours. For the group's investigator and negotiator it is a powerful tool of intrigue, but it is a rank-9 slot for something that can be planned, so a scroll is the better way to carry it.""")

n('Shapechange', '400030', 'DDD', """Shapechange is a battle form that can change shape quickly, and like Metamorphosis it stops Cyrus using Aspera, Spellstrike or Arcane Cascade while it lasts. At rank 9 his own fighting outclasses every form it offers, so it has no place in his plan.""")

n('Summon Ancient Fleshforged', '445000', 'ACD', """Summon Ancient Fleshforged gives Cyrus four powerful effects that touch only enemies. The Thorn Caller is the standout for him: every enemy within 200 feet becomes off-guard and dazzled with no save until the end of his next turn, which turns on Laughing Shadow's extra damage for every Strike and makes every ally's attacks more accurate, and then it hurls six heavy attacks as it leaves. The Bone Breaker's enfeebling works on a success too, which weakens a whole enemy force.

It takes a whole turn, so it cannot go into a Spellstrike, but it rewards the turn handsomely. It is one of the best uses of a rank-9 slot against a group.""")

n('Summon Draconic Legion', '400000', 'CDD', """Summon Draconic Legion works as Incarnate Draconic Legion does: a full turn for a line and a cone of heavy damage that strike everyone in them, allies included. Its breaths deal acid, cold, electricity, fire or poison, where the arcane version of Incarnate Draconic Legion deals force or mental damage. A Spellstrike with a strong rank-9 spell does comparable work and leaves Cyrus the rest of his turn.""")

n('Under Sunless Skies', '044500', 'DDD', """Under Sunless Skies is an impossible spell, usable once in a lifetime, with a cost beyond the group's means and a lasting mark on its caster. Its effect would decide a battle between armies, but it has no sensible place in Cyrus's spellbook.""")

n('Vampiric Revelry', '402200', 'BDD', """Vampiric Revelry affects only enemies, so Cyrus can cast it while surrounded and while his allies fight beside him, and it shields him with temporary Hit Points as it does. Its damage is moderate for rank 9 and does nothing to undead or constructs, and it cannot go into a Spellstrike, since its area is an emanation. Against living enemies pressing around him it is a good choice that also protects his allies in the three-action version.""")

n('Cataclysm', '600000', 'FCF', """A magus never gains rank-10 slots, so Cyrus cannot prepare Cataclysm. It is on the arcane list, though, so he can cast it from a rank-10 scroll, and in a large battle at the highest levels its damage over a huge area, cutting through resistances, could be worth the scroll's price of about 8,000 gp. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")


# ───────────────────────── batch 46: remaining entries, rank 10 ─────────────────────────
n('Conquering Soldiers', '045500', 'FBF', """A magus never gains rank-10 slots, so Cyrus can only cast Conquering Soldiers from a scroll. It would be worth one in a final battle: every enemy across a huge area is frightened even on a successful save, and the army's departure then strips his allies of their penalties and gives the whole group a large bonus to everything for three rounds. It takes a whole turn, and a rank-10 scroll costs about 8,000 gp, so it is a spell for the most important fight of the campaign. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Dragon Turret', '500000', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Dragon Turret from a scroll. It gives a heavy cone of force damage every round he sustains it, which costs the action he needs for recharging his Spellstrike, and the breath affects allies in its path. For the price of a rank-10 scroll, about 8,000 gp, his own Spellstrikes do comparable work. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Fated Confrontation', '030300', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Fated Confrontation from a scroll. It sets up a duel between the group's best fighter and the enemy's leader, protected for a round from interference and favoured by fate for a minute. The protection also stops his other allies helping in that first round, and the scroll costs about 8,000 gp, so it suits a story moment more than a tactical one. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Freeze Time', '000550', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Freeze Time from a scroll. It suits his relic's theme of time and gives him three extra turns to raise defences, cast lasting buffs on himself, build walls and reach the perfect position before his enemies can respond. He cannot attack during the frozen time, though, and area spells cast then do not deal their initial damage, so its value lies in preparation rather than damage. At about 8,000 gp a scroll, it is an extravagance. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Gate', '000005', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Gate from a scroll. It can take the whole group, or an army, to another plane, or bring allies through to the battlefield, which a story at the highest levels may demand. Interplanar Teleport covers most planar travel for less, so a rank-10 scroll is worth buying only when the story calls for a gate. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Indestructibility', '000600', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Indestructibility from a scroll. It makes him untouchable for a round, which can carry him through a deadly area spell or a boss's strongest turn, but it costs two actions plus the actions to draw the scroll and regrip Aspera, and lasts only one round. At about 8,000 gp it is an expensive insurance policy. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n("Jassim's Allegiance", '500000', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Jassim's Allegiance from a scroll. It deals two rounds of heavy area damage, but its departing emanation strikes allies as well as enemies, and for the price of a rank-10 scroll his own spells do comparable work with more control. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Manifestation', '000005', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Manifestation from a scroll. A scroll of it is a spell held in reserve for whatever problem arises, from Foresight to a healing or divine spell he could never otherwise cast. It always takes three actions, though, and a rank-9 scroll of a particular spell costs far less when the need can be foreseen. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Nullify', '000400', 'FDF', """A magus never gains rank-10 slots, so Cyrus could only cast Nullify from a scroll, and a reaction from a scroll needs the scroll already in his hand when the enemy casts, which Aspera in both hands does not allow. Even if he could, the Hit Points it costs against a high-rank spell are severe. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Planar Collision', '532000', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Planar Collision from a scroll. It devastates a huge area and leaves it hazardous for a year, which suits a battle between armies, but it affects his allies as well as his enemies and scatters creatures out of his reach. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")


# ───────────────────────── batch 47: remaining entries, rank 10 ─────────────────────────
n('Remake', '000004', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Remake from a scroll. It can restore a destroyed heirloom, key or piece of evidence from a fragment, which may matter to a story, and a scroll bought for that purpose is the only way he would use it. Whether it could restore a relic such as Aspera is for the GM. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Shadow Army', '235000', 'FBF', """A magus never gains rank-10 slots, so Cyrus can only cast Shadow Army from a scroll. It affects only enemies, lasts a minute and punishes every enemy that stays in a huge area each turn; choosing off-guard turns on Laughing Shadow's extra damage against every enemy that fails, and slowed takes an action from each. It is one of the few rank-10 spells that suits his fighting, and worth a scroll for a final battle. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Summon Oliphaunt of Jandelay', '530020', 'FDF', """Summon Oliphaunt of Jandelay requires a Mythic Point, which only a mythic character has, and Cyrus is not one; a magus also never gains rank-10 slots. It has no place in his plans. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Veil of Broken Reality', '055003', 'FDF', """Veil of Broken Reality is an impossible spell, usable once in a lifetime, with a cost beyond reach and a lasting curse that would erase Cyrus from the memories of everyone he knows. A magus also never gains rank-10 slots. It has no sensible place in his plans. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")

n('Wish', '000005', 'FCF', """A magus never gains rank-10 slots, so Cyrus can only cast Wish from a scroll. Like Manifestation, which replaced it in the remaster, a scroll of it is a reserve answer to whatever problem arises, at about 8,000 gp, though a scroll of the particular spell needed costs far less when the need can be foreseen. There are no rank-10 wands. Rank-10 scrolls are available in the campaign from level 19.""")
