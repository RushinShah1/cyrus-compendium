import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Thief of Fortune', '000201', 'CDD',
  """Cyrus attempts to counteract a beneficial spell lasting 10 minutes or less on a creature within 30 feet. If he succeeds, the spell does not end; he gains its effect as well, and each round that both of them benefit counts as two rounds of its duration.""",
  """Thief of Fortune copies a buff, either from an enemy that has protected or strengthened itself, or from an ally whose spell Cyrus would also like to have. Copying an ally's Haste or Heroism gives him the same benefit for the cost of halving its duration for both of them, which is usually still enough for one fight. It needs a successful counteract check and a buff worth copying, and it costs two actions and a rank-3 slot for something that the original caster could often have cast on him directly. It is a clever option rather than a regular one."""),

c('Transcribe Conflict', '000101', 'DDD',
  """Over a minute, Cyrus writes a detailed account of a fight from the last hour and attempts to Recall Knowledge about one kind of foe in it, using his spell DC minus 10. On a success he learns about that foe and gains +1 to initiative against that exact kind of creature for an hour; higher ranks raise the bonus, lengthen the duration and at rank 8 extend it to allies.""",
  """Transcribe Conflict pays off only when the group fights the same kind of creature again within the hour, and then it gives +1 to Cyrus's initiative, which already benefits from Incredible Initiative. The written account and the Recall Knowledge check have some value after a fight against an unfamiliar foe, but Magus's Analysis and his Lores already serve that purpose. It is not worth a slot or an item."""),

c('Unseasonable Squall', '130020', 'BDD',
  """A blast of wind fills a 20-foot burst within 60 feet until Cyrus's next turn, putting out small fires and dispersing fog and mist. Each Medium or smaller creature in the area when it is cast, or that moves into it, must succeed at a Fortitude save or be knocked prone; a critical failure, or any failure by a flying creature, pushes it 30 feet, knocks it prone and deals 2d6 bludgeoning damage.""",
  """Unseasonable Squall can knock down a whole group of Medium or smaller enemies at once on failed Fortitude saves, and it brings fliers crashing down. A prone enemy is off-guard to everyone, which turns on Laughing Shadow's extra damage, and must spend an action to Stand, which provokes Reactive Strike from level 6 if it is within his reach. Targeting Fortitude makes it reliable against nimble skirmishers.

The burst is too large for Expansive Spellstrike without catching himself and his allies, so it belongs in the first round, cast at a group before the two sides meet. Large creatures are not affected at all, so it is a spell for groups of human-sized enemies rather than for monsters.""",
  change='It knocks prone every Medium or smaller creature in a 20-foot burst that fails its save, which is strong opening control against a group.'),

c('Wall of Radiance', '112000', 'DDD',
  """Over three actions, Cyrus creates a wall of light up to 60 feet long and 10 feet high for a minute. Creatures beside it are dazzled, and a creature that moves through it takes 2d6 fire damage with a basic Fortitude save; at rank 4 the wall also conceals creatures on either side from each other and deals 3d6.""",
  """Wall of Radiance does not stop anyone crossing it, so for a whole turn of actions it gives only minor damage to those who walk through and dazzled to creatures standing beside it, which can include his allies and himself. A wall that blocks movement or sight is worth a turn in some fights, and this one does neither until rank 4. It is not worth a slot for someone whose turns are built around Spellstrike.""",
  change='Three actions for a wall that anyone can walk through for minor damage is not worth a slot.'),

c('Bridge of Vines', '010003', 'CBC',
  """Over three actions, Cyrus grows a bridge of vines 10 feet wide and up to 60 feet long from his feet, which can span difficult terrain and low obstacles or climb to higher ground, and lasts 10 minutes. He and his allies use it normally, while any other creature on it must save against tripping and entangling vines.""",
  """Bridge of Vines gets the whole group across a chasm, up a cliff or over a swamp at once, and it turns against any enemy that tries to follow. It is a dependable answer to an obstacle and does nothing else, and a turn spent creating it in a fight is rarely worth it. A scroll carried for difficult ground is the best way to have it, since the need is easy to see coming."""),

c('Call the Blood', '200000', 'DDD',
  """A living creature within 60 feet takes 8d4 void damage with a basic Fortitude save as its blood streams into Cyrus's mouth. A living caster without void healing becomes sickened 2 if the target takes damage; each rank adds 2d4.""",
  """Call the Blood deals below-average damage for its rank, does nothing to undead or constructs, and leaves Cyrus sickened 2 whenever it works, which lowers his attacks, AC and saves until he spends actions to recover. The benefits it grants are for undead casters only. It is a poor spell for him at any rank."""),

c('Clownish Curse', '002000', 'DDD',
  """A creature Cyrus touches attempts a Will save, and for a round on a success, an hour on a failure or permanently on a critical failure, it rolls twice and takes the worse result on Acrobatics, Stealth and Thievery checks, and any failure on them becomes a critical failure. Its movements become clumsy and noisy.""",
  """Clownish Curse hampers the skills of a sneaking or tumbling enemy, such as an assassin, a thief or a creature that would use Acrobatics to Escape a grab. Those checks are rarely what decides a fight, and on a successful save it lasts only a round. It is too narrow for a rank-4 slot.""",
  change='A penalty to three skills, lasting a round on a successful save, is too narrow for a rank-4 slot.'),

c("Daydreamer's Curse", '002001', 'CDD',
  """A creature Cyrus touches attempts a Will save. On a success, for 10 minutes it rolls twice and takes the worse result on Medicine, Nature, Perception and Survival checks, and cannot critically succeed at Perception or at checks for concentrate actions; on a failure this is permanent, and on a critical failure every concentrate check is also a degree worse.""",
  """Daydreamer's Curse can go into a Spellstrike, since it targets Will, and even a successful save leaves the target worse at Perception for ten minutes, which helps allies hide from it or deceive it. On a failure the curse is permanent, which makes it more useful as a tool against a guard or a recurring foe than in a fight, where the target's Perception has usually already been rolled for initiative. It is narrow for a rank-4 slot."""),

c('Deathless March', '004000', 'CDD',
  """Cyrus chants a marching song that quickens undead creatures within 20 feet for a minute, for Striding only, and forces every living creature there to attempt a Will save. A living creature becomes frightened 1 on a success, frightened 2 on a failure, and frightened 3 and paralysed for a round on a critical failure.""",
  """Deathless March is a fear effect that reaches every living creature within 20 feet of Cyrus and frightens them even on a successful save, which makes it a strong debuff when he is surrounded. It does not distinguish between enemies and allies, so it is only safe when his allies are further away, such as after he has teleported into the middle of a group with Dimensional Assault. Any undead enemies nearby are quickened instead, and creatures immune to fear or mental effects ignore it. It is worth a slot only for a fight where he expects to stand among living enemies on his own.""",
  change='It frightens every living creature within 20 feet, even on a success, rather than only affecting undead allies as the old reason said.'),

c('Favorable Review', '000002', 'DCD',
  """A creature Cyrus touches attempts a Will save, and on a failure it cannot speak ill of a creature, place or performance he names for a week, since every attempt turns into praise. On a critical failure this is permanent and its attitude toward the subject improves by two steps; at rank 8 it affects up to 10 creatures within 60 feet.""",
  """Favorable Review can silence a critic or a hostile witness, which might matter in a scene of courtly intrigue where Cyrus is negotiating. It needs a touch and a failed save against the incapacitation trait, and a target that succeeds is unaffected, though it believes the spell was harmless. Such a moment is planned in advance and rare, so it is worth a scroll at most."""),
]
