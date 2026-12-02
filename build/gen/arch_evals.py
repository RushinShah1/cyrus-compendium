# Archetype dedications: ratings, grade, label and evaluation for each card in the
# Archetypes section of the feats page. Applied after feat_evals, so entries here
# replace the earlier dedication entries.
#
# Standard for the evaluations: the first sentence names the dedication and gives the
# judgement; full sentences that carry their reasons; later feats of the archetype are
# named where they are the reason to take it; nothing about how a judgement was reached.
from feat_evals import F

ARCH_ROLES = [('damage', 'Offence'), ('shieldmagic', 'Defence'), ('occult', 'Spellcasting'),
              ('team', 'Allies'), ('utility', 'Utility'), ('star', 'Flavour')]

MULTI = ['Witch', 'Psychic', 'Exemplar', 'Rogue', 'Commander', 'Investigator', 'Wizard',
         'Runesmith', 'Bard', 'Champion', 'Guardian', 'Monk']
OTHER = ['Runescarred', 'Time Mage', 'Living Nexus', 'Mortal Herald', 'Chronoskimmer', 'Sentinel',
         'Eagle Knight', 'Mauler', 'Provocator', 'Scroll Trickster', 'Familiar Master', 'War Mage',
         'Blessed One', 'Ulfen Guard', 'Spellmaster', 'Spellshifter', 'Shadowcaster', 'Marshal']
MULTI = [n + ' Dedication' for n in MULTI]
OTHER = [n + ' Dedication' for n in OTHER]


def a(n, r, g, plan, ev=None):
    n += ' Dedication'
    if ev is None:
        ev = F[n][3]
    F[n] = (r, g, plan, '\n\n'.join(' '.join(p.split()) for p in ev.strip().split('\n\n')))


# ── Multiclass dedications ──
a('Witch', '115443', 'S', 'Planned at 9')

a('Psychic', '414313', 'A', 'Alternative at 9', """
Psychic Dedication grants the same access to occult spellcasting as Witch Dedication and is the
stronger of the two in a fight. Its first psi cantrip from the Tangible Dream is Figment or Shield,
and the feat that matters is Psi Development, which adds Imaginary Weapon and the ability to amp it.
Delivered through a Spellstrike at level 10, Imaginary Weapon deals 6d6 force damage, or 10d6 when
amped, and the difference grows by 1d6 with every later rank. Each amp spends a Focus Point that
would otherwise go to a conflux spell, so he gives up a recharge for the extra damage, and Psi
Development takes the place of a class feat. It gives no familiar, which leaves it behind Witch
Dedication outside combat.""")

a('Exemplar', '510104', 'A', 'Alternative at 9', """
Exemplar Dedication adds more damage than any other single feat open to Cyrus. It grants one ikon,
and Noble Branch can be a polearm, so with Aspera as the ikon every Strike deals 2 extra spirit
damage per weapon damage die. That is 4 with a striking rune and 6 with greater striking, doubled on
a critical hit, and it applies to Reactive Strikes as well as Spellstrikes. The ikon's transcendence
adds further spirit damage after a hit, but with a single ikon the spark then leaves it and takes an
action to recall, so he usually keeps the spark where it is. Second Ikon at 12 removes that cost. An
ikon also suits a weapon that is a growing relic. It adds no occult spellcasting, so his allies would
still be without that tradition.""")

a('Rogue', '340143', 'B', 'Alternative at 9', """
Rogue Dedication is a sound choice for the two things Cyrus most often lacks, which are a strong
Reflex save and an off-guard target. The dedication itself gives a skill feat, two trained skills
and Surprise Attack, and its value lies in the feats behind it. Evasiveness at 12 makes his Reflex
save master five levels before Canny Acumen would. Dread Striker treats frightened creatures as
off-guard to him, so Fear prepares a target for Laughing Shadow's extra damage, and Gang Up lets him
flank with any ally who also has the target in reach, which a 10-foot reach makes routine. Mobility
lets a Stride of half his Speed pass without triggering reactions, and Skill Mastery raises two
skills and adds a skill feat. Sneak Attacker adds precision damage against off-guard targets with
an agile weapon, so Aspera qualifies, and Laughing Shadow already has him striking off-guard enemies.
Each of these feats takes the place of a class feat.""")

a('Commander', '220514', 'A', 'Alternative at 9', """
Commander Dedication suits Cyrus's training better than any other dedication and gives his allies
more than it gives him. It grants two tactics that work from Intelligence, of which he prepares one.
Pincer Attack costs one action, lets each ally Step as a reaction, and makes any enemy an ally ends
beside off-guard to his melee attacks, which supplies the condition Laughing Shadow depends on.
Strike Hard! spends two actions to give an ally a Strike as a reaction. Tactical Excellence adds two
tactics and a second prepared, and Plant Banner gives allies within 30 feet temporary Hit Points
that renew each round. The tactics need a banner and use his allies' reactions, so they are worth
less beside allies who already rely on their reactions, and the dedication gives no occult
spellcasting.""")

a('Investigator', '310244', 'B', 'Alternative at 9', """
Investigator Dedication offers Cyrus a way to know an attack roll before he commits a spell to it.
Investigator's Stratagem grants Devise a Stratagem,
which rolls the d20 for his next Strike in advance for one action, so a poor roll can be answered
with a save spell cast normally and a good one with his strongest Spellstrike. The substitution
applies only to agile or finesse melee weapons, which Aspera's agile trait satisfies. It is a fortune effect and cannot be combined with Sure Strike. Known
Weaknesses adds a Recall Knowledge check to each use, Strategic Assessment reveals a target's lowest
save on a hit, and Skill Mastery and Master Spotter raise two skills and his Perception. Weighing a
decision before acting is already part of his character.""")

a('Wizard', '115123', 'B', 'Alternative at 9', """
Wizard Dedication is the most direct way for Cyrus to prepare more spells each day. The dedication
adds two prepared cantrips, and Basic Wizard Spellcasting then grants a slot at each of ranks 1, 2
and 3, all of which he fills from the spellbook he already keeps and casts with Intelligence. Arcane
Breadth adds one more slot at the lower ranks, and Expert Wizard Spellcasting brings ranks 4, 5 and
6 at levels 12, 14 and 16. Arcane School Spell gives a third focus spell. The slots always sit well
below his highest rank, so they suit spells whose effect does not depend on rank, and each step
takes the place of a class feat. It matches his schooling exactly without adding anything new to
him.""")

a('Runesmith', '310215', 'B', 'Alternative at 9', """
Runesmith Dedication adds steady damage to Aspera and fits a rune-marked weapon better than any
other dedication. It lets Cyrus keep one rune etched from his daily preparations, and two from level
9. Esvadir, etched on a slashing weapon, adds 2 persistent bleed damage per weapon damage die to
every Strike, which is 4 with a striking rune. Persistent damage arrives at the end of the target's
turn and does nothing to creatures that do not bleed, so it is worth less than the Exemplar's
immediate damage, but it asks nothing of him during a fight. Tracing Studies later lets him draw
runes in combat for one or two actions. The dedication also trains Crafting and works from
Intelligence.""")

a('Bard', '103513', 'B', 'Alternative at 9', """
Bard Dedication gives Cyrus occult spellcasting and, with one further feat, the strongest support
for his allies of any dedication. Anthemic Performance grants Courageous Anthem, a one-action
cantrip that gives every ally within 60 feet a +1 status bonus to attack rolls, damage rolls and
saves against fear for a round. Used every round it adds more to a group of five than any single
attack of his own, but it takes the action he would otherwise spend recharging Spellstrike or
casting Shield, so it fits the turns on which he is not attacking. The bard's spells use Charisma,
which is his weakest attribute. It suits his sociable manner well enough.""")

a('Champion', '151402', 'B', 'Alternative at 9', """
Champion Dedication is mainly a way into heavy armour for Cyrus, with a protective reaction behind
it. Because he is already trained in light and medium armour, the dedication trains him in heavy
armour and raises that training whenever his armour proficiency improves. Full plate gives 1 more AC
than his current armour, and its bulwark trait adds 2 to his Reflex saves against damaging effects,
at a cost of 5 feet of Speed. Champion's Reaction then gives an ally within 15 feet resistance equal
to 2 plus his level when an enemy damages them, and the justice cause adds a Strike if that enemy is
within his reach. The dedication binds him to a deity's edicts and anathema, which suits him only
once his story includes that devotion, and the reaction competes with Reactive Strike.""")

a('Guardian', '040302', 'C', 'Alternative at 9', """
Guardian Dedication gives Cyrus heavy armour and a way to draw attacks away from his allies, which
is more protection than his usual place in a fight calls for. Like Champion and Sentinel it trains
him in heavy armour and keeps pace with his armour proficiency, so full plate adds 1 AC and 2 to
Reflex saves against damaging effects for 5 feet of Speed. Taunt costs one action and gives a chosen
enemy a −1 penalty to any attack that leaves him out, and makes it off-guard for a round when it
makes one. Guardian's Intercept lets him take physical damage in an ally's place once every 10
minutes. He meets its Strength and Constitution prerequisites from level 5.""")

a('Monk', '030001', 'C', 'Alternative at 9', """
Monk Dedication has a single use for Cyrus, which is Perfection's Path at 12. That feat raises one
save in which he is an expert to master, and chosen for Reflex it does what the rogue's Evasiveness
does. The dedication itself improves only his fists, and the rest of the archetype rewards fighting
unarmed and unarmoured, so Rogue Dedication gives far more for the same two feats.""")

# ── Other archetypes ──
a('Runescarred', '124035', 'A', 'From level 2', """
Runescarred Dedication fits Cyrus's character better than any other archetype and gives him spells
that never need preparing. The dedication makes him an expert in Arcana, trains a Lore and grants
one arcane cantrip as an innate spell. Spell Runes adds a once-a-day innate spell at each of ranks
1, 2 and 3, and Greater Spell Runes adds ranks 4, 5 and 6 at levels 10, 12 and 14, two levels before
a spellcasting archetype would reach them. Each rune holds one fixed spell that cannot be
heightened, and innate spells use Charisma, so the runes suit spells without a saving throw such as
Sure Strike, Haste and Fly, or attack spells delivered through a Spellstrike, which use the Strike's
roll. Living Rune holds one armour property rune on his body in addition to those on his armour,
although not one limited to a category of armour. The glowing runes match the arcane tattoos he
already carries and his study of Netherese magic.""")

a('Time Mage', '224214', 'A', 'From level 6', """
Time Mage Dedication gives Cyrus a third focus spell eight levels before Hasted Assault does, along
with several feats that serve a prepared spellcaster. Delay Consequence is a reaction that postpones
the damage and other effects of a hit on anyone within 30 feet for a round, which gives healing time
to arrive or lets an ally act before falling. A third focus spell also raises his focus pool to 3,
the most it can hold. Future Spell Learning
adds Haste, Slow, Quicken Time and four other spells to his spellbook, and Spell Acceleration lets
him cast a spell two or more ranks below his highest for one action fewer once a day, which allows
Haste and a Spellstrike in the same turn. Delay Consequence uses his reaction and a Focus Point,
both of which he has other uses for. With the pool already at 3 and a one-action Haste available
once a day, Hasted Assault is no longer needed for either purpose, which leaves his level 14 class
feat open. The study of time sits naturally beside his other scholarship.""")

a('Living Nexus', '440114', 'A', 'From level 2', """
Living Nexus Dedication gives Cyrus a strong use for his third action and a reliable way to heal
himself. Its reaction, Absorb Magic, triggers whenever another creature within 30 feet casts a
spell, his allies included, and leaves him overflowing for a minute with a +1 status bonus to saves
against magic, a state he then spends on one of the archetype's actions. Aether Blast deals 1d12 force damage per four levels to a
creature within 30 feet for one action, with a basic Reflex save and no attack roll, so it loses
nothing by following a Spellstrike. Healing Nexus restores 30 Hit Points for one action once every
10 minutes, rising by 5 every two levels from 10. Steal Magic's Breath at 12 reduces an enemy
spell's damage by 6d6 for everyone it targets. The reaction competes with Reactive Strike, and each
use needs a fresh absorption. A mage who draws in the magic around him is a close match for a
Spellguard.""")

a('Mortal Herald', '250324', 'A', 'From level 12', """
Mortal Herald Dedication is a powerful defensive archetype for the last third of Cyrus's career,
provided his story has brought him into a deity's service. It is a level 12 feat that requires
worship of a specific deity and master proficiency in Religion or that deity's skill. Once a day it
lets him cast Heal on himself at a rank equal to half his level, with the two-action version's
effect for one action, or as a free action when he would fall to 0 Hit Points. Feats from level 14
add a fly Speed equal to his Speed, a teleport to an ally's side, a reroll against mental effects
and Herald's Weapon. A few of its later feats require Mythic Points. It suits a scholar and soldier
who becomes the chosen servant of a deity of magic.""")

a('Chronoskimmer', '332114', 'A', 'From level 2', """
Chronoskimmer Dedication is a strong archetype for Cyrus because its best feats turn the most
important rolls of the day in his party's favour. Turn Back the Clock lets him reroll a failed
saving throw or skill check once a day with a +1 bonus. Guide the Timeline, also once a day, makes
an ally roll an attack roll or skill check twice and keep the higher result, or makes an enemy roll
twice and keep the lower one unless it succeeds at a Will save. With one or two fights a day, both
are available in nearly every fight and for the checks that matter most outside them, and Reset
the Past at level 14 lets him use one of them a second time.

The dedication also improves his initiative. When he rolls initiative he can use Stabilize Your
Timestream, which sets his result to 10 plus his initiative modifier, or Destabilize Your
Timestream, which replaces the roll with a DC 11 flat check: on a success his result is 19 plus his
modifier, and on a failure it is 1 plus his modifier. Whichever he chooses, he acts before an enemy
whose result ties with his. Against a single enemy, Destabilize Your Timestream is about as likely
to put him first as a normal roll. Against a group it is far more likely, because a success puts
him above nearly every enemy result, where a normal roll has to beat each of them. Combat
Premonition instead lets two allies roll initiative twice while he rolls twice and keeps the worse
result, so that they act early and he acts shortly before them in every later round.

The feats do not directly enhance his core gameplan of broad spellcasting and powerful
Spellstrikes, instead providing valuable dice manipulation and flexibility. One other point to
note is that while additional reactions are always valuable and powerful, Cyrus will have one
reaction to split between several valuable defensive reaction spells, Reactive Strike and Shield
Block from the Shield cantrip.""")

a('Sentinel', '050001', 'B', 'From level 2', """
Sentinel Dedication is the largest defensive gain available to Cyrus and the one that sits least
comfortably with a Laughing Shadow. It trains him in heavy armour and raises that training with his
armour proficiency. Full plate gives 1 more AC than his current armour, and its bulwark trait
replaces his Dexterity with +3 on Reflex saves against damaging effects, a gain of 2. Mighty
Bulwark, at level 10 for a sentinel, raises that to +4 and applies it to every Reflex save, which
improves his weakest save by 3 and makes a later Canny Acumen for Reflex unnecessary. Armor
Specialist adds resistance to slashing damage equal to 2 plus the armour's potency rune. The armour
costs 5 feet of Speed and 2 more Bulk.""")

a('Eagle Knight', '310314', 'B', 'From level 2', """
Eagle Knight Dedication can serve as the training of a civic guard, and five of its feats together
make Cyrus much more dangerous on his enemies' turns. Reactive Striker grants Reactive Strike at
level 4, two levels before his class feat would, which frees that class feat. Interpose moves him to
an ally, exchanges their positions and makes a Strike. Tactical Reflexes at 12 gives a second
reaction each round for Reactive Strike, and Immediate Rebuke at 14 lets Reactive Strike answer any
Strike against an ally by a creature within his reach, which at 10 feet covers most of a melee. The
dedication's own benefit depends on rolling Diplomacy for initiative, which his Charisma makes a
poor choice, and Immediate Rebuke requires Commitment to Justice first. Its prerequisites, Diplomacy
and Society, are skills he already has.""")

a('Mauler', '300302', 'B', 'From level 2', """
Mauler Dedication improves the turns on which Cyrus does not Spellstrike. The dedication gives him
the critical specialisation effect of two-handed weapons. Slam Down is a two-action Strike followed
by a Trip, with the multiple attack penalty applied only after both, and Crashing Slam at 10 turns a
hit into an automatic critical Trip. A prone enemy is off-guard, which raises Laughing Shadow's
damage, and it provokes Reactive Strike when it stands. Aspera's trip trait already lets him Trip
for one action, so the gain is the Trip's accuracy and, later, its certainty. It has no particular
connection to his character.""")

a('Provocator', '420311', 'B', 'From level 10', """
Provocator Dedication is worth considering for one feat, Pin to the Spot, and asks a good deal for
it. The dedication is level 10 and requires Charisma +2, which means two attribute boosts taken from
Wisdom and with them 2 points of Will and Perception by level 10. Pin to the Spot, at 14, is a
two-action Strike that leaves a damaged target restrained as though he had critically succeeded at a
Grapple, with no check and no free hand. A restrained creature cannot attack and must spend actions
to Escape, and the condition lasts until the end of his next turn unless he moves. It replaces a
Spellstrike on the turn he uses it. Against a single dangerous enemy it is among the strongest
things he could do, but the archetype's arena showmanship has little to do with him.""")

a('Scroll Trickster', '004233', 'B', 'From level 2', """
Scroll Trickster Dedication gives Cyrus extra spells each day in the form of temporary scrolls.
Basic Scroll Cache provides a rank-1 scroll each day from level 6 and a rank-2 scroll from 8, and
Expert Scroll Cache adds rank 3 at 12, rank 4 at 14 and rank 5 at 16. Each can hold any common spell
from a tradition whose skill he has trained, chosen that morning, so they give breadth beyond his
own spellbook. A scroll must be drawn and held, which costs an action and a hand in a fight, and a
spell from outside his traditions needs a Trick Magic Item check that the dedication improves. They
serve best for spells cast before or between fights.""")

a('Familiar Master', '002144', 'B', 'From level 2', """
Familiar Master Dedication gives Cyrus a familiar without a spellcasting dedication, or a stronger
one alongside Witch Dedication. Taken alone it grants a familiar with two abilities, and taken when
he already has one it grants Enhanced Familiar and four abilities. Incredible Familiar at 10 raises
that to six, which is enough for Spell Battery, Familiar Focus and Cantrip Connection together with
the abilities that make the familiar useful as a scout. Familiar Conduit lets a spell originate from
the familiar. It adds nothing to his own attacks or defences.""")

a('War Mage', '211314', 'B', 'From level 2', """
War Mage Dedication adds forced movement to Cyrus's area damage spells and fits a mage trained to
fight beside soldiers. When he casts a damaging area spell from a slot, a number of creatures equal
to his Intelligence modifier that fail their saves are moved 10 feet each after the spell resolves,
with no further check, which can pull enemies into reach, push them out of it or separate them from
an ally. Intimidating Spell makes creatures that fail against such a spell frightened 1, at the cost
of an action. Shielding Formation is a sustained focus spell that gives allies within 30 feet +1 AC.
Most of its remaining feats require wizard features he does not have.""")

a('Blessed One', '032302', 'C', 'From level 2', """
Blessed One Dedication gives Cyrus a dependable heal and a third focus spell from level 2. Lay on
Hands restores 6 Hit Points per spell rank for one action and does not depend on Charisma, and used
on an ally it also grants +2 AC for a round. As a third focus spell it raises his focus pool to 3
long before Hasted Assault, although every point spent healing is one not spent on a conflux spell.
Mercy and Blessed Denial later remove or lessen harmful conditions. His allies already include
healers, so its worth is as an emergency measure.""")

a('Ulfen Guard', '220403', 'C', 'From level 2', """
Ulfen Guard Dedication is a bodyguard's archetype, which matches the origin of the Spellguard, but
it asks Cyrus to stand beside the ally he protects. Designate Ally costs one action and gives an
adjacent ally +2 to AC and Reflex saves for a minute while they stay adjacent. Guarded Mind rerolls
a failed save against a mental effect once every 10 minutes, and Protective Strike at 10 is a
reaction Strike against any creature that moves next to the designated ally or attacks them in
melee. It requires training in Intimidation and binds him never to abandon that ally. He usually
fights 10 feet from his enemies and moves often, so the adjacency is harder for him to keep than it
is for a fighter with a shield.""")

a('Spellmaster', '031125', 'C', 'From level 6', """
Spellmaster Dedication has the closest theme to a Spellguard of any archetype and gives modest
protection against enemy spells. It is a level 6 feat that adds +2 to checks to Identify Magic.
Spellmaster's Ward at 10 is a focus spell that surrounds him with up to three runes, each of which
absorbs 2d6 damage from the next spell to harm him. Spellmaster's Resilience at 12 gives +1 to saves
and resistance 5 against spells of one chosen tradition, and Spellmaster's Tenacity turns a critical
failure against such a spell into a failure. These help only against spellcasters, and the ward
takes actions and a Focus Point he would otherwise use to attack.""")

a('Spellshifter', '022325', 'C', 'From level 2', """
Spellshifter Dedication matches Cyrus's skills and background closely but is awkward to use with a
two-handed weapon. It lets him alter ongoing spells with Arcana checks: Dismantle Spell attempts to
counteract one, Reactive Spellshift acts on a spell as it is cast, and Redirect Spell at 12 moves an
effect to a different target. Arcana is his strongest skill, and tending and unpicking magic suits
someone raised around a city's wards. Every use requires him to hold a small conduit in one hand,
and Aspera occupies both, so he would have to release and regrip the weapon each time.""")

a('Shadowcaster', '022013', 'C', 'From level 2', """
Shadowcaster Dedication matches the name of his hybrid study more than its needs. It removes his
ability to cast light spells and grants Cloak of Shadow, a focus spell that dims bright light around
a creature so that it is concealed from onlookers without darkvision or low-light vision. Many
creatures have one or the other, and the spell does nothing in light that is already dim. Shadow
Reservoir at 10 lets him cast one chosen spell of each lower rank spontaneously by giving up a
prepared spell of that rank, which adds flexibility without adding slots.""")

a('Marshal', '010313', 'C', 'From level 2', """
Marshal Dedication offers Cyrus little, because its best features are stances and Arcane Cascade is
already his stance. Only one stance can be active at a time, so Strategist Stance, which would
otherwise suit his Warfare Lore, and the other marshal stances are closed to him in practice. What
remains is a 15-foot aura that gives +1 to saves against fear, expert Diplomacy, and To Battle!,
which spends two actions to give an ally a Strike as a reaction. Commander Dedication does the same
work without the conflict.""")

COMBINE = [
    "After taking a dedication he must take two more feats from that archetype before another dedication. Multitalented's dedication is exempt.",
    "The free archetype variant adds one archetype feat at every even level, which allows three archetypes of three feats each by level 18.",
    "Time Mage and Spellmaster begin at level 6, Provocator at 10 and Mortal Herald at 12.",
    "Arcane Cascade is a stance, so an archetype's stance cannot be active with it.",
    "He has one reaction a round, and from level 6 Reactive Strike competes with every reaction an archetype grants.",
    "His focus pool cannot exceed 3. Hasted Assault brings it to 3 at level 14, so an earlier third focus spell means that feat is no longer needed for the pool.",
    "Innate spells use Charisma unless their source says otherwise, and cannot be heightened.",
]
