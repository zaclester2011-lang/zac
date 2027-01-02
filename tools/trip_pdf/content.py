# Everything printed in the trip PDF. Times are Zac's own, from his handwritten pages.
# Row: (time, kind, text). Kinds: fly drive boat walk swim do eat rest sleep wait
LEGS = [
 dict(id='kolaka', title='Getting there and Kolaka', days='Days 1 to 3', text='Fly from London, sleep one night in Jakarta, then go straight to the first blue lake.',
      box=(120.6,122.2,-4.55,-3.45), pts=[('Danau Biru',-3.664,121.200,'r'),('Kolaka',-4.05,121.60,'r'),('Airport',-4.337,121.524,'l')], path=[('road',[2,1,0])]),
 dict(id='wawonii', title='Wawonii island', days='Days 4 to 6', text='A quiet island off Kendari with one of the best waterfalls of the trip.',
      box=(122.25,123.45,-4.55,-3.6), pts=[('Kendari',-3.975,122.58,'l'),('Langara',-4.026,122.99,'b')], path=[('boat',[0,1])]),
 dict(id='muna', title='Muna island', days='Days 7 to 12', text='Jellyfish, hidden lakes, six Mokos in one day, painted caves, and a rainforest hike to Gua Inoli.',
      box=(121.95,123.3,-5.7,-4.5), pts=[('Raha',-4.83,122.72,'r'),('The Mokos',-5.171,122.583,'r'),('Kadena',-5.318,122.531,'r'),('Inoli and Maobu',-5.29,122.33,'l'),('Baubau',-5.462,122.606,'b')], path=[('road',[0,1,2,3]),('boat',[2,4])]),
 dict(id='peleng', title='Peleng and Banggai Laut', days='Days 13 to 17', text='A slow day at Paisu Pok, a spring and a reef, then a private boat to four beaches.',
      box=(122.5,123.95,-1.85,-0.7), pts=[('Luwuk',-0.953,122.788,'l'),('Paisu Pok',-1.218,122.972,'b'),('Salakan',-1.309,123.291,'r'),('Oyama',-1.51,123.516,'r')], path=[('boat',[0,2,3]),('road',[2,1])]),
 dict(id='luwuk', title='Luwuk', days='Days 18 to 22', text='Seven waterfalls, two small islands, and the climb to the upper pool.',
      box=(122.45,123.75,-1.45,-0.45), pts=[('Luwuk and the waterfalls',-0.953,122.788,'b'),('Pulo Dua',-0.83,123.42,'t')], path=[('road',[0,1])]),
 dict(id='labengki', title='Labengki, Sombori and home', days='Days 23 to 29', text='The best part, saved for last. Five of the eight highest scores are here.',
      box=(121.95,123.05,-4.15,-3.1), pts=[('Kendari',-3.975,122.58,'r'),('Labengki Nirwana',-3.486,122.4645,'r'),('Sombori',-3.275,122.397,'l')], path=[('boat',[0,1,2])]),
]

# name: (score, short description)
W = {
 'Danau Biru Kolaka': (15.5,'The blue lake. Park 200 m away, then hundreds of steps down to the water.'),
 'Batu Belah': ('16*','A split in the rock with a 5 m deep turquoise channel and a tunnel under the road. Unmarked turning.'),
 'Tumburano': (17,'Three levels of waterfall. Go to the top level first for the big pool, then swim your way down.'),
 'Danau Napabale': (12.5,'A salt lake joined to the sea by a low rock tunnel that you go through by boat.'),
 'Lohia jellyfish lake': (14.5,'Swim with jellyfish that do not sting. No jumping in, no touching, no sun cream.'),
 'Randano Ghaghe': (16.5,'A green and turquoise lake in the forest. Hikers only found it in 2016.'),
 'Moko 1': (None,'The wild one. Forest all round and no path, and nobody has written about it.'),
 'Moko 2': (None,'About 100 m past Moko 1, and just as hidden.'),
 'Moko Permandian': (13.5,'The easy one, with the road and the car park.'),
 'Moko Morete': (16,'The best of the six.'),
 'Moko Panjang': (15.5,'The long one. An 833 m walk from Morete.'),
 'Moko 5': (None,'Zac found this one on the map.'),
 'Pantai Morano': (None,'A beach to finish on, 241 m from Moko 5.'),
 'Gua Bidadari': (15,'A small, cold, clear blue pool about 2 m deep at the back of a cave.'),
 'Gua Laumehe': (None,'A lit cave walk with rock art and a salty pool at the end. Probably just to look at, not to swim in.'),
 'Gua Maobu': (16,'An open blue pool in the rock. The cliff jump is about 8 m.'),
 'Gua Inoli': (16.5,'The big one: 2 km of rainforest, a very steep descent, then an extremely blue cave pool.'),
 'Paisu Pok': (13,'Very clear blue water with sunken trees to snorkel over.'),
 'Paisu Batango': (14,'A spring by the sea. It needs high tide, because at low tide it is mud.'),
 'Teluk Kawalu': (14,'A bay with a reef to snorkel.'),
 'Pantai Mandel': (None,'The first stop on the boat day. Go in knowing nothing.'),
 'Tanjung Gundul': (17,'A limestone arch, white pebbles and healthy coral. Also called Batu Lobang.'),
 'Pasir Panjang (Banggai Laut)': (None,'A beach in the same village area as Oyama.'),
 'Pantai Oyama': (17,'Turquoise water described as "clear as glass". You can only get there by boat.'),
 'Laumarang': (15,'A waterfall about 30 m high, with a turquoise pool you can stand in and a cave behind it.'),
 'Akar Darah': (None,'A waterfall on the hike, 45 minutes to swim.'),
 'Air Terjun 801': (None,'An emerald pool to finish the walk.'),
 'Kamumu': (13.5,'Shallow steps of water you can sit in, with deeper pools higher up.'),
 'Uwe Molino': (None,'Pools between the rocks, 300 m down some steps. Free, and nothing is sold there.'),
 'Pulo Dua': (15.5,'Two small islands. Snorkel the reef and climb the stairs for the view.'),
 'Piala': (12.5,'A deep pool, 4 m in places, so bring a float.'),
 'Mokokawa': (16,'A waterfall with a pool on every level. The bottom pool is the safest.'),
 'Uwe Sangkolong': (None,'The upper pool. A spring deep in the forest that no river runs out of.'),
 'Teluk Cinta': (12.5,'The bay next to the resort. You can walk there.'),
 'Mauwang': (17.5,'Seven little islands with snorkelling, five minutes from the resort.'),
 'Pasir Panjang (Labengki)': (16.5,'The long beach, with time for lunch, swimming and snorkelling.'),
 'Tobelo': (17.5,'A hidden lagoon that you reach through a cave at low tide.'),
 'Mahumalalang': (17,'A blue lagoon over a short climb. The colour is best before 13:00.'),
 'Twin Lagoon': (16,'One lagoon open to the sea, and one hidden behind a wall of rock.'),
 'Kayangan': (18,'The highest score of the whole trip. Shallow turquoise lagoons with two viewpoints above them.'),
 'Goa Berlian': (15.5,'A dry cave with ancient handprints. Do not touch them.'),
 'Gua Allo': (17,'A sea cave with an inner pool. Walk in at low tide, swim in at high tide.'),
 'Air Kiri': (16.5,'Swimming and snorkelling to finish the best day.'),
}

DAYS = [
 dict(n=[1,2], leg='kolaka', t='London to Jakarta', sleep='Night 1 on the plane, night 2 in Jakarta', rows=[
  ('17:00','fly','London to Jakarta. You land at 15:35 the next day'),('Evening','sleep','One night in Jakarta. Stay at the airport and go to bed early')],
  w=[], good=['Your next flight is at 04:35, so you need to be back at the airport by about 02:30.']),
 dict(n=[3], leg='kolaka', t='Danau Biru', sleep='Sutan Raja Hotel, Kolaka', rows=[
  ('04:35 – 08:00','fly','Jakarta to Makassar'),('08:00 – 09:45','wait','1 h 45 to change planes'),('09:45 – 10:45','fly','Makassar to Sangia Nibandera airport, Kolaka'),
  ('11:00 – 14:00','drive','Airport to Danau Biru'),('14:00 – 15:30','swim','Danau Biru'),('15:30 – 17:30','drive','To Sutan Raja Hotel')],
  w=['Danau Biru Kolaka'], good=['Book both flights together, so the airline has to help if the first one is late.']),
 dict(n=[4], leg='wawonii', t='Across to Wawonii', sleep='Homestay Pantai Kampa', rows=[
  ('05:30 – 10:00','drive','Sutan Raja Hotel to Kendari ferry port'),('10:00 – 11:30','wait','Buy tickets and food'),
  ('11:30 – 15:00','boat','KMP Bahteramas, Kendari to Langara'),('15:00 – 15:30','drive','To the homestay')],
  w=[], check=['This is the only ferry to Wawonii on a Tuesday. If you miss it, you wait until Wednesday.','Google Maps shows the name of a different ship (Benoa to Bitung). At the port, ask for KMP Bahteramas to Langara.']),
 dict(n=[5], leg='wawonii', t='Tumburano falls', sleep='Homestay Pantai Kampa', rows=[
  ('Morning','drive','Homestay to Tumburano'),('Daytime','swim','Tumburano. Start at the top level and swim down'),('Before sunset','drive','Back to the homestay')],
  w=['Tumburano'], check=['Stay out of the water near the falls after heavy rain.']),
 dict(n=[6], leg='wawonii', t='Batu Belah', sleep='Homestay Pantai Kampa', rows=[
  ('Morning','drive','Homestay to Batu Belah'),('Around midday','swim','Batu Belah'),('Before sunset','drive','Back to the homestay')],
  w=['Batu Belah'], good=['It is best with a high tide and the sun overhead. If you leave on 31 July, low tide is about 09:00 and high tide about 14:55, so swim from about 12:30 to 14:30.']),
 dict(n=[7], leg='muna', t='Wawonii to Muna', sleep='DJ Hotel, Raha', rows=[
  ('06:00','drive','Homestay to Langara port'),('07:00 – 12:00','boat','KMP Bahteramas, Langara to Kendari. It will probably be in by about 10:30'),
  ('12:00 – 13:00','drive','Across Kendari to the other port, Pelabuhan Nusantara'),('13:00 – 15:30','boat','Kendari to Raha'),('15:30','walk','10 minutes to DJ Hotel')],
  w=[], check=['The Friday ferry leaves at 07:00. The next one is 16:00, which is too late for the boat to Raha.','The two boats use different ports in Kendari.']),
 dict(n=[8], leg='muna', t='Napabale and the jellyfish lake', sleep='DJ Hotel, Raha', rows=[
  ('07:30 – 08:15','drive','To Danau Napabale, stopping to buy lunch'),('08:15 – 08:35','walk','Down to the lake. Get the paddle boards and load the motorboat'),
  ('08:40 – 09:15','swim','Swim and paddle in the inner lagoon'),('09:20 – 10:30','swim','Go under the rock tunnel and swim in the outer lagoon'),
  ('10:45 – 11:30','boat','To the jellyfish lake landing spot, and eat lunch'),('11:40 – 12:30','walk','Hike to the jellyfish lake'),('12:30 – 13:45','swim','Lohia jellyfish lake'),
  ('14:00 – 14:50','walk','Hike back to the boat'),('15:00 – 15:25','boat','Back to Napabale'),('15:30 – 15:40','do','Pay the boat company and walk to the car'),('15:50 – 16:20','drive','To DJ Hotel')],
  w=['Danau Napabale','Lohia jellyfish lake'],
  check=['Ask the boatman before you set off: if the tunnel is shut at 15:00, where will the boat drop you? On every start date, low tide suits the way out in the morning, but by 15:00 the tide is nearly full.',
         'Crocodiles have been reported near Napabale, and one about 3 m long was moved from the beach there. Ask the locals that morning, before anyone gets in.']),
 dict(n=[9], leg='muna', t='Randano Ghaghe', sleep='DJ Hotel, Raha', rows=[
  ('08:40 – 10:00','drive','To the start of the hike, stopping to buy lunch'),('10:15 – 12:00','walk','Rainforest hike'),('12:15 – 13:45','swim','Randano Ghaghe'),
  ('13:45 – 14:15','eat','Lunch, and dry off'),('14:20 – 16:00','walk','Hike back'),('16:15 – 17:15','drive','To DJ Hotel')],
  w=['Randano Ghaghe'], check=['The lake is salty and joined to the sea, so ask about crocodiles first. Take a local guide, because there is no proper path.']),
 dict(n=[10], leg='muna', t='The bridge, the zipline and the painted caves', sleep='DJ Hotel, Raha', rows=[
  ('11:00 – 11:30','drive','To Puncak Kars Masalili, and get lunch'),('11:30 – 11:45','do','Pay and go in'),('11:45 – 12:15','do','Cross the bridge and stand on both summits'),
  ('12:15 – 13:30','do','Flying fox zipline. Both runs, twice'),('13:30 – 13:45','drive','To the caves'),('13:45 – 14:30','eat','Lunch'),
  ('14:35 – 14:45','do','Meet the caretaker'),('14:45 – 15:35','do','Liang Metanduno'),('15:45 – 15:55','walk','To Liang Kabori'),('16:00 – 16:40','do','Liang Kabori'),('16:45 – 17:15','drive','To DJ Hotel')],
  w=[], good=['This is your dry day. The cave paintings are very old, so look but do not touch.']),
 dict(n=[11], leg='muna', t='The six Mokos', sleep='Kadena Glamping Dive Resort', rows=[
  ('08:00 – 10:00','drive','To Moko Permandian, stopping to buy food'),('10:00 – 10:15','walk','To Moko 1'),('10:15 – 10:45','swim','Moko 1'),('10:45 – 11:20','swim','Walk to Moko 2 and swim'),
  ('11:20 – 11:45','walk','To Moko Permandian'),('11:50 – 12:15','eat','Lunch'),('12:20 – 12:50','swim','Moko Permandian'),('12:50 – 13:00','walk','To Moko Morete'),('13:00 – 13:30','swim','Moko Morete'),
  ('13:30 – 13:50','walk','To Moko Panjang'),('13:50 – 14:20','swim','Moko Panjang'),('14:20 – 14:30','walk','To Moko 5'),('14:30 – 15:00','swim','Moko 5'),('15:00 – 15:10','walk','To Pantai Morano'),
  ('15:10 – 15:30','swim','Pantai Morano'),('15:40 – 16:45','drive','To Kadena Glamping Dive Resort')],
  w=['Moko 1','Moko 2','Moko Permandian','Moko Morete','Moko Panjang','Moko 5','Pantai Morano'],
  check=['Check that the driver can collect you from Pantai Morano. If not, it is a 1.5 km walk back to the car.','No food is sold out there. Google Maps says Moko Morete is closed, so ask at Permandian. The water is part salt, so ask about crocodiles first.','Pack everything in the morning. You are changing hotels.']),
 dict(n=[12], leg='muna', t='The south Muna caves', sleep='Zenith Premiere Hotel, Baubau', rows=[
  ('07:00 – 07:30','drive','To Gua Bidadari. Buy a lot of food'),('07:30 – 07:40','walk','To the cave'),('07:45 – 08:10','swim','Gua Bidadari'),('08:15 – 08:25','walk','Back to the car'),('08:25 – 09:10','drive','To Gua Laumehe'),
  ('09:15 – 10:30','do','Walk in and explore Gua Laumehe'),('10:40 – 11:15','drive','To Gua Maobu, and down the steps'),('11:20 – 12:10','swim','Gua Maobu and the cliff jump'),('12:15 – 13:05','eat','Big lunch'),
  ('13:05 – 13:45','walk','2 km through the rainforest'),('13:45 – 14:05','walk','The steep part. Be careful'),('14:10 – 15:35','swim','Gua Inoli'),('15:35 – 15:55','walk','Back up the steep part'),('15:55 – 16:35','walk','Back to the car'),
  ('16:40 – 17:45','drive','To Wamengkoli ferry terminal'),('18:00 – 19:05','boat','Ferry to Baubau'),('19:10 – 20:00','eat','Find dinner'),('20:00 – 20:15','drive','To the hotel')],
  w=['Gua Bidadari','Gua Laumehe','Gua Maobu','Gua Inoli'],
  check=['Danau Fotu, a lake in the same area as Maobu and Inoli, has crocodiles, and a 16-year-old was bitten there in 2022. Never swim at Fotu. Ask in Lalibo village before anyone gets in at Maobu or Inoli.',
         'Ask in Lalibo if the Inoli path is open and if there is a rope for the steep part.','Check how deep Maobu is before anyone jumps.']),
 dict(n=[13], leg='peleng', t='Baubau to Peleng', sleep='Paisu Pok Lodge', rows=[
  ('06:45 – 07:10','drive','To Baubau airport'),('07:15 – 08:40','wait','Security and boarding'),('08:40 – 09:50','fly','Baubau to Makassar'),('09:50 – 13:05','eat','3 h 15 in Makassar. Get lunch'),
  ('13:05 – 14:20','fly','Makassar to Luwuk'),('14:45 – 15:15','drive','To the ferry port in Luwuk'),('16:00 – 20:00','boat','Ferry to Salakan. Eat dinner on the way'),('20:15 – 22:45','drive','To Paisu Pok Lodge'),('23:00','sleep','Bed')],
  w=[], check=['Check that the 16:00 boat is running that day. Boats to Salakan have stopped and started again before.','Book the car in Salakan before you go. It is a long drive in the dark.']),
 dict(n=[14], leg='peleng', t='Paisu Pok, the slow day', sleep='Paisu Pok Lodge', rows=[
  ('Morning','rest','Sleep in. No alarm'),('Lunch','eat','Bonua Kaanan Azzam'),('4 hours','swim','Paisu Pok. Rent a wooden boat')],
  w=['Paisu Pok'], good=['The water looks clearest when the sun is high, so be there around midday.']),
 dict(n=[15], leg='peleng', t='Batango and Kawalu', sleep='Salakan, place not picked yet', rows=[
  ('10:30 – 10:45','walk','To Mata Air Paisu Batango'),('10:50 – 12:00','swim','Paisu Batango'),('12:05 – 12:15','drive','To Kawalu Bay, and get set up'),('12:15 – 14:15','swim','Teluk Kawalu reef'),
  ('14:30 – 17:00','drive','To Salakan'),('17:00 – 17:30','eat','Dinner')],
  w=['Paisu Batango','Teluk Kawalu'], good=['Batango needs high tide. If you leave on 31 July, the tide stays high all morning, so 10:50 works. Later start dates need an earlier swim. See the start date page.']),
 dict(n=[16], leg='peleng', t='The private boat day', sleep='Salakan, place not picked yet', rows=[
  ('09:00 – 09:45','boat','Salakan port to Pantai Mandel'),('09:45 – 10:45','swim','Pantai Mandel'),('10:45 – 11:30','boat','To Tanjung Gundul'),('11:30 – 12:30','swim','Tanjung Gundul'),
  ('12:30 – 12:50','boat','To Pasir Panjang'),('12:50 – 13:50','swim','Pasir Panjang'),('13:50 – 14:10','boat','To Oyama'),('14:10 – 16:10','swim','Pantai Oyama, with a packed lunch'),
  ('16:10 – 17:15','boat','Back to Salakan port'),('17:15 – 18:45','eat','Dinner in town')],
  w=['Pantai Mandel','Tanjung Gundul','Pasir Panjang (Banggai Laut)','Pantai Oyama'],
  check=['Ask the boatman if Oyama to Salakan really takes 1 h 5. It is the longest open-sea stretch, and you want to be in before dark.','Oyama has mangroves round it, so ask about crocodiles.']),
 dict(n=[17], leg='peleng', t='Back to Luwuk', sleep='Swiss-Belinn Luwuk', rows=[
  ('Morning','rest','Relaxed morning'),('14:30','eat','Lunch in town'),('15:15','drive','To the ferry port'),('16:00 – 18:30','boat','Salakan to Luwuk'),('18:30 – 19:30','eat','Dinner, then the hotel')],
  w=[], check=['Ask about this boat the evening you arrive in Salakan (Day 15), so you have time to change plans if it is not running.']),
 dict(n=[18], leg='luwuk', t='Laumarang and the big hike', sleep='Swiss-Belinn Luwuk', rows=[
  ('10:00 – 10:30','drive','To the Laumarang trail, 3Q66+5X3 on Google Maps'),('10:30 – 11:00','walk','Down to the waterfall'),('11:00 – 12:45','swim','Laumarang and its cave'),('12:45 – 13:15','walk','Climb back to the path'),
  ('13:15 – 14:15','walk','Hike to Akar Darah, past Air Terjun Tangga Tangga'),('14:15 – 15:00','swim','Akar Darah'),('15:00 – 15:15','walk','To 801'),('15:15 – 16:00','swim','Air Terjun 801'),
  ('16:00 – 16:30','walk','Climb out to the pick-up point, 3P7W+PC on Google Maps'),('16:30 – 17:00','drive','To the hotel')],
  w=['Laumarang','Akar Darah','Air Terjun 801'],
  check=['The ridge is not a marked trail. Take a local guide, and download the map to use offline.','Agree with the driver: 16:30 at the pick-up point. If you are not there by 17:00, the driver goes back to the start.']),
 dict(n=[19], leg='luwuk', t='Kamumu and Uwe Molino', sleep='Swiss-Belinn Luwuk', rows=[
  ('10:00 – 10:40','drive','To Kamumu'),('10:40 – 11:00','walk','To the waterfall'),('11:00 – 13:30','swim','Kamumu and its upper pools, with lunch'),('13:30 – 14:30','drive','Walk out, then drive towards Luwuk'),
  ('14:30 – 14:40','walk','300 m down the steps to Uwe Molino'),('14:40 – 16:10','swim','Uwe Molino'),('16:10 – 16:40','drive','Back up the steps, then to the hotel')],
  w=['Kamumu','Uwe Molino']),
 dict(n=[20], leg='luwuk', t='Pulo Dua', sleep='Swiss-Belinn Luwuk', rows=[
  ('06:30 – 09:30','drive','Luwuk to Balantak'),('09:30 – 09:45','boat','Cross in a local fishing boat. Agree to be picked up at 14:30'),('09:45 – 14:30','swim','Pulo Dua. Snorkel, hike the stairs, climb down to the beaches, eat lunch'),
  ('14:30 – 14:45','boat','Back to Balantak'),('14:45 – 17:45','drive','To the hotel')],
  w=['Pulo Dua'], check=['A man spearfishing further along this coast, at Masama, was killed in November 2026, and it looked like a crocodile attack. Ask the fishermen before anyone gets in, and stay out if they say it is not safe.'],
  good=['The sea here is calmest from March to September.']),
 dict(n=[21], leg='luwuk', t='Piala, the easy afternoon', sleep='Swiss-Belinn Luwuk', rows=[
  ('Morning','rest','Free'),('13:00 – 13:30','drive','To PLTMH Hanga-Hanga'),('13:30 – 13:40','walk','To the waterfall'),('13:40 – 16:40','swim','Piala and its upper level, with lunch'),('16:40 – 17:20','drive','Walk out, then to the hotel')],
  w=['Piala'], check=['Bring a float. After heavy rain in the hills, do not swim near the fall.']),
 dict(n=[22], leg='luwuk', t='Mokokawa and the upper pool', sleep='Swiss-Belinn Luwuk', rows=[
  ('07:00 – 07:30','drive','Luwuk to the Tontouan junction'),('07:30 – 08:20','drive','Up the Tontouan road'),('08:20 – 09:05','walk','Trek to Mokokawa'),('09:05 – 12:05','swim','Mokokawa. Lower pools, lunch, relax'),
  ('12:05 – 12:45','walk','Climb to Uwe Sangkolong'),('12:45 – 14:45','swim','Uwe Sangkolong'),('14:45 – 15:25','walk','Back down'),('15:25 – 16:10','walk','Through the jungle to the car'),('16:10 – 17:30','drive','To the hotel')],
  w=['Mokokawa','Uwe Sangkolong'],
  check=['The climb is very steep, 50 to 60 degrees. Decide at the bottom, and do not do it in the rain.','There was a plan to use this spring for the town water supply, starting in 2026. Ask in Luwuk if you can still visit.']),
 dict(n=[23], leg='labengki', t='Luwuk to Kendari', sleep='Claro Hotel, Kendari', rows=[
  ('13:00 – 13:20','drive','Check out, then to Luwuk airport'),('13:20 – 15:05','wait','Bags, security and gate'),('15:05 – 16:15','fly','Luwuk to Makassar'),('16:15 – 17:15','wait','1 hour to change planes'),
  ('17:15 – 18:15','fly','Makassar to Kendari'),('18:15 – 19:00','drive','To Mauki restaurant'),('19:00 – 20:00','eat','Dinner at Mauki'),('20:00 – 20:15','drive','To the hotel')], w=[]),
 dict(n=[24], leg='labengki', t='To Labengki', sleep='Labengki Nirwana Resort', rows=[
  ('06:30 – 06:40','drive','Hotel to Kendari port'),('07:00 – 09:30','boat','Kendari to Labengki Nirwana'),('10:00 onwards','swim','Explore the resort and Teluk Cinta. Relax')],
  w=['Teluk Cinta'], check=['Ask the resort to confirm the 07:00 boat and exactly where it leaves from.']),
 dict(n=[25], leg='labengki', t='Mauwang and Pasir Panjang', sleep='Labengki Nirwana Resort', rows=[
  ('09:00 – 10:00','walk','Climb Kimaboe hill'),('10:00 – 10:05','boat','To Mauwang'),('10:05 – 13:00','swim','Explore, swim and snorkel at Mauwang'),('13:00 – 13:25','boat','To Pasir Panjang'),
  ('13:30 – 16:55','swim','Pasir Panjang, with lunch'),('16:55 – 17:20','boat','To the resort')], w=['Mauwang','Pasir Panjang (Labengki)']),
 dict(n=[26], leg='labengki', t='The three lagoons', sleep='Labengki Nirwana Resort', rows=[
  ('09:00 – 09:15','boat','To the Tobelo cave'),('09:15 – 09:30','walk','Through the cave'),('09:30 – 10:50','swim','Tobelo'),('10:50 – 11:05','walk','Back through the cave'),('11:05 – 11:35','boat','To Mahumalalang'),
  ('11:35 – 13:30','swim','Mahumalalang'),('13:30 – 14:00','eat','Lunch on the boat'),('14:00 – 14:15','boat','To Twin Lagoon'),('14:15 – 14:25','walk','Climb over the rock wall'),('14:25 – 16:00','swim','Twin Lagoon, inside'),
  ('16:00 – 16:10','walk','Climb back'),('16:10 – 17:10','swim','Twin Lagoon, outside'),('17:10 – 17:20','boat','To the resort')],
  w=['Tobelo','Mahumalalang','Twin Lagoon'],
  alt=('Order for 31 July or 14 August starts','Low tide is near midday. On 14 August, go 15 minutes later. Boat times are estimates.',[
   ('08:15 – 08:35','boat','To Mahumalalang'),('08:35 – 10:20','swim','Mahumalalang'),('10:20 – 10:50','boat','To the Tobelo cave'),('10:50 – 11:05','walk','Through the cave'),('11:05 – 12:25','swim','Tobelo'),
   ('12:25 – 12:40','walk','Back through the cave'),('12:40 – 13:10','eat','Lunch on the boat'),('13:10 – 13:30','boat','To Twin Lagoon'),('13:30 – 13:40','walk','Climb over the rock wall'),('13:40 – 15:15','swim','Twin Lagoon, inside'),
   ('15:15 – 15:25','walk','Climb back'),('15:25 – 16:25','swim','Twin Lagoon, outside'),('16:25 – 16:35','boat','To the resort')]),
  check=['The Tobelo cave is the only way in and out, and it closes as the tide rises. The boatman decides when you go in and when you leave.','Everyone needs a helmet, a torch, water shoes and a life vest, and an adult goes with you.','Ask if you can swim in the inside Twin Lagoon.']),
 dict(n=[27], leg='labengki', t='Sombori, the big one', sleep='Labengki Nirwana Resort', rows=[
  ('07:15 – 08:15','boat','To Kayangan'),('08:15 – 08:45','do','Kayangan viewpoint 1'),('08:45 – 10:15','swim','Kayangan lagoons, the long swim'),('10:15 – 10:50','do','Kayangan viewpoint 2'),('10:50 – 11:15','swim','Kayangan again'),
  ('11:15 – 11:30','boat','To Goa Berlian'),('11:30 – 12:30','do','Goa Berlian, the dry cave'),('12:30 – 13:00','eat','Lunch'),('13:00 – 13:15','boat','To Gua Allo'),('13:15 – 14:30','swim','Gua Allo and its pools'),
  ('14:30 – 14:45','boat','To Air Kiri'),('14:45 – 16:40','swim','Air Kiri'),('16:40 – 17:40','boat','To the resort')],
  w=['Kayangan','Goa Berlian','Gua Allo','Air Kiri'],
  check=['There is no spare day for this. If you swap it with Day 25, you get a second chance when the sea is rough.','The viewpoints are sharp rock with a drop and no rail. Wear closed shoes and go one at a time near the edge.','Ask for the speedboat. A wooden boat takes about twice as long.']),
 dict(n=[28,29], leg='labengki', t='Home', sleep='On the plane', rows=[
  ('Morning','rest','Last swim, pack, lunch'),('13:00 – 14:20','boat','Private speedboat to Tanasa'),('14:20 – 15:10','drive','To Kendari airport'),('15:10 – 17:20','wait','Bags, security and gate'),('17:20 – 19:15','fly','Kendari to Jakarta'),
  ('19:15 – 21:40','wait','2 h 25 to change planes'),('21:40 – 05:50','fly','Jakarta to Istanbul. You land the next day'),('05:50 – 08:05','wait','2 h 15 to change planes'),('08:05 – 09:10','fly','Istanbul to London Gatwick')],
  w=[], check=['These are winter flight times. In summer 2026 the same flights left Jakarta at 21:00 and Istanbul at 07:55, landing at Gatwick at 09:55. Search again with the real date before booking.',
         'A 21:00 flight leaves only 1 h 45 in Jakarta to collect bags, change terminals and check in again. That is too tight, and a flight around midnight is safer.',
         'It has to be the private speedboat. The normal boat gets to Kendari at about 15:30, which is too late to be safe.']),
]
