import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Spectral Hand', '000101', 'DDD',
  """For a minute, a semi-corporeal hand crawls along the ground to deliver Cyrus's touch spells to a target within 120 feet, using his normal attack bonuses. It has his AC and saves, and any damage destroys it and deals 1d6 damage to him.""",
  """Spectral Hand lets Cyrus deliver touch spells at a distance, but Spellstrike already carries them to the end of Aspera's reach with the Strike's attack roll. Using the hand would mean giving up Spellstrike for his spell attack modifier, after spending two actions and a slot, with damage to him if the hand is hit. It works against his plan."""),

c("Spy's Mark", '000003', 'CBC',
  """Over three actions, Cyrus places a symbol on a wall or other fixed surface he touches for an hour. While within 100 feet of it, he can spend an action to see, hear and smell through it with all his senses; it lasts 8 hours with a 500-foot range at rank 4, and until his next preparations with a mile's range at rank 9.""",
  """Spy's Mark turns a brief visit into lasting surveillance. Touching a wall during an audience, a dinner or a search leaves a point through which Cyrus can later watch and listen to the room from outside, which suits the intrigue and investigation he leads. The symbol is visible and can be scrubbed off by anyone who notices it, so it must go somewhere unremarkable. A scroll or wand used for a planned infiltration is the best way to carry it.""",
  change='It lets Cyrus watch and listen through a mark left on a wall, which is a real surveillance tool for his investigations.'),

c('Steel Fortifications', '010001', 'CCD',
  """Over three actions, Cyrus conjures up to three Large metal barricades within 120 feet for 10 minutes, each with AC 10, Hardness 9 and 60 Hit Points. Medium and larger creatures treat their spaces as difficult terrain, small or prone creatures inside them gain cover, and a broken barricade can cause bleed damage to creatures beside it.""",
  """Steel Fortifications builds obstacles that slow enemies crossing an open approach and give cover to small or prone allies. They do not block movement or give cover to standing creatures of normal size, and they take a whole turn to create. Their value is in preparing a position before an attack that the group can see coming, so a scroll suits it better than a slot."""),

c("Summoner's Precaution", '000100', 'DDD',
  """Over 10 minutes, a summoner prepares a reaction that lasts until the next daily preparations: when the eidolon takes damage that would drop the summoner to 0 Hit Points, the eidolon unmanifests and the summoner takes no damage.""",
  """Summoner's Precaution requires an eidolon, which Cyrus does not have. It has no use for him."""),

c("Summoner's Visage", '000001', 'DDD',
  """For 10 minutes, a summoner's eidolon becomes an identical twin of its summoner, gaining +4 to Deception checks to Impersonate them. At rank 4 it lasts an hour.""",
  """Summoner's Visage requires an eidolon, which Cyrus does not have. It has no use for him."""),

c('Thermal Remedy', '000300', 'CCB',
  """Over a minute, Cyrus seasons up to a gallon of drink or 5 pounds of food so that up to 10 creatures who eat it gain 5 temporary Hit Points, fire resistance 2 or +1 to saves against disease for an hour. At rank 4 it grants two benefits, larger ones, for 2 hours, and at rank 7 all three, larger again, for 8 hours.""",
  """Thermal Remedy turns a meal into protection for the whole group, giving everyone temporary Hit Points before a fight they can see coming. At rank 2 the amount is small and the hour is short, but from rank 4 it gives 10 temporary Hit Points and fire resistance to everyone for two hours, and at rank 7 it covers a full day's travel. It needs a minute and some food, so it is cast before a fight rather than in one, which makes a wand used each day the natural way to have it.""",
  change='It gives the whole group temporary Hit Points or fire resistance from one meal, which is real protection rather than a mundane job.'),

c('Thunder Echo', '000003', 'CBB',
  """Cyrus claps out a harmless burst of static that fills a 120-foot emanation, passing through walls, for 10 minutes. Hidden chambers, objects and creatures in the area spark, and all creatures gain +2 to Perception checks to locate them.""",
  """Thunder Echo helps the whole group find secret doors, hidden compartments and lurking creatures across a large area, and it passes through walls, so it covers a whole floor of a building at once. The bonus applies to every creature, so enemies searching for a hidden ally gain it too. It is a spell for searching a site, which makes a scroll or wand the natural way to have it."""),

c('Timely Reminder', '000001', 'DDD',
  """Over three actions, Cyrus whispers a message of up to 8 words that will sound in his own head at a time he chooses within the next year. At rank 5 he can send it to another willing creature he knows on the same plane.""",
  """Timely Reminder delivers a short message to Cyrus later, which a note in his pocket does as well. The rank-5 version can deliver a timed message to an ally, but Sending does more for a similar slot. It is not worth a slot or an item."""),

c('Timely Tutor', '000001', 'DDD',
  """For as long as Cyrus sustains it and keeps touching it, up to a minute, his familiar adds his spellcasting attribute modifier to Recall Knowledge with a Lore of his choice. The familiar needs the speech ability to share what it learns.""",
  """Timely Tutor lets the familiar Cyrus gains at level 9 attempt a knowledge check with his help, but Cyrus is trained in more Lores than the familiar and makes better checks himself. It adds nothing he lacks."""),

c('Tracing Bond', '000002', 'CCC',
  """Over 10 minutes, Cyrus and a willing creature he touches become linked for 8 hours, each always knowing the direction and distance to the other on the same plane. Once during that time, either can send the other a single wordless distress signal with an action.""",
  """Tracing Bond suits a day when the group splits up, such as when Cyrus negotiates in a palace while an ally scouts outside, since each knows where to find the other and can call for help once. It gives no details beyond the signal, and Message or Sending carries actual words. A scroll or wand for such days is enough."""),
]
