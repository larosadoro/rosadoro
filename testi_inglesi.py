# -*- coding: utf-8 -*-
"""
Le pagine in inglese (Dacia ed Elias, 8.12.2026): la home e quattro pagine per chi ci legge dall’estero, sotto /en/.
Le traduzioni sono di Claude, riviste e corrette da Dacia l’8.12 (la home l’ha riscritta lei). La voce resta la sua:
un testo inglese non si cambia senza di lei, e quando cambia il testo italiano di una di queste pagine si aggiorna
anche l’inglese (LINGUE in costruisci.py dice quali sono le coppie).

Gli stessi gettoni dei testi italiani ({→cartella}, {img:…}, {foto:…}, {se-stripe}, {mensili}, {portale}…): la costruzione
porta i pagamenti di Stripe sulla pagina in inglese (locale=en), con lo stesso segno delle pagine italiane.
Un collegamento a una pagina ancora solo in italiano porta hreflang="it" e accanto «(in Italian)».
"""

# la home inglese (testo di Dacia, 8.12, ripulito con lei)
HOME_EN = dict(
    saluto="Welcome",
    tagline=("This foundation was created so that everything a person built and held—great or small—may keep bearing fruit and "
             "sowing good in the lives of others. It is a commitment of love and continuity, lived out in tending the land with "
             "respect, caring for people, and walking beside them at the end of life with devotion, dignity, and gentleness."),
    chi_siamo=("Fondazione La Rosa d’Oro is an Italian charity (Ente del Terzo Settore) based in Milan, set up on 26 February 2026 and "
               "registered on the Single National Register of the Third Sector (RUNTS). La Rosa d’Oro was born to stay close to people "
               "at every stage of life, in time and space. It starts with the land that feeds us, reaches people who are unwell or "
               "vulnerable—whose lives can still turn for the better—stays with those nearing the end of their lives, and stands by "
               "the people they leave behind."),
    operato="None of this happens without the people around us, our local community.",
    cerca=(
        "doctors and other health workers, farmers, social workers, legal advisers and other professionals to work with, of any age "
        "and background, who want to make themselves useful and work in the service of others;",
        "people who give or leave it part of what they have—in their lifetime or in their will—so that it may be looked after with "
        "care and that good may go on living, over time and for everyone, after them;",
        "young people nurturing projects of social, ecological, agricultural, technological, scientific, artistic or research value, "
        "to help them develop their skills and bring their projects to life—amid the complexity of today’s world—so as to cultivate "
        "beauty, nourish the future, sow hope, bring light and promote the wellbeing of the community.",
    ),
    pagine=("Who we are, the projects raising funds right now, the people and organisations we work with, and how to donate from "
            "abroad. The rest of the site is still in Italian: we are translating it step by step. If you have any questions, please "
            "do not hesitate to write to us in English at {email}."),
)

TESTI_EN = {}

# ------------------------------------------------------------ About us (Chi siamo)
TESTI_EN["en/about-us"] = dict(
    sotto="By your side, from earth to heaven.",
    motto=True,
    corpo="""
<figure class="logo-grande"><img src="{img:logo.jpg}" alt="The Foundation’s logo: a rose among ears of wheat, in a golden circle" width="720" height="720"></figure>
<p>The <strong class="oro">Fondazione La Rosa d’Oro</strong> is a non-profit organisation recognised by the Single National Register of the Third Sector, based in Milan and established on 26 February 2026. What characterises us:</p>
<ul class="stelle">
<li>we <strong class="oro">listen</strong> closely and with full attention to each person and each local community, and catch what goes unsaid;</li>
<li>we are able to <strong class="oro">mediate</strong>, that is, to ease dialogue and resolve conflicts within families and communities (for instance when a will is being drawn up). This goes hand in hand with networking: the relational and strategic skill of building, developing and keeping long-term relationships with people, businesses and public and private institutions, and of creating community networks that foster horizontal subsidiarity. International cooperation in particular allows us to achieve stronger results;</li>
<li><strong class="oro">hard work</strong> and <strong class="oro">gumption</strong>, to bring a project or an ideal to life in practice, with concrete, active and tireless commitment;</li>
<li><strong class="oro">responsibility</strong>: becoming agents of small and great changes for the community, without long waiting lists;</li>
<li>the <strong class="oro">courage</strong> to work for the common good, with integrity and a civic, altruistic spirit of solidarity, for example through social, agricultural, landscape, health and social-care services and projects;</li>
<li>a spirit of <strong class="oro">innovation</strong> and <strong class="oro">research</strong>: we support scientific, artistic and social progress to create a positive impact and nourish the soul;</li>
<li><strong class="oro">transparency</strong>: ethical and accountable management of our assets, and <strong class="oro">consistency</strong> between our stated aims and our actions.</li>
</ul>
<p class="citazione">It takes courage to stand up and speak—and just as much to sit down and listen.</p>
<p class="tre-parole">Faith, Love and Hope</p>
<p>The Foundation is non-profit and pursues civic, solidarity and social-benefit aims, working in the social and health-and-social-care fields. It is fully <strong>operational</strong>: it promotes, creates and runs projects, offering goods and services itself.</p>
<h3>What was the Foundation born for?</h3>
<p>Here are the main activities set out in the statute. They are taking shape step by step, as partners come closer to the Foundation.</p>
<p class="citazione">We cultivate the land, we welcome and care for every person, we watch over the path of life until its end.</p>
<div class="offerte">
<div class="box">
<h4>Care for people</h4>
<p>Medical, nursing and spiritual accompaniment at the end of life: our commitment goes beyond medical and nursing care, and offers accompaniment that also touches the spiritual sphere, ensuring dignity, relief and human warmth at every stage of life, up to its most delicate moments.</p>
<p class="avviata"><span class="spunta" role="img" aria-label="Already under way:">✓</span> <a class="link" href="{→eventi-e-formazione/formazione-accompagnamento}#quietude-italia-2027" hreflang="it">Quietude Italia</a> (in Italian), in collaboration with <a class="link" href="https://quietude.support/" rel="noopener">Quietude®</a></p>
<p>Care for vulnerable people: the elderly, people with chronic illnesses or addictions, children and young people in difficulty or affected by post-traumatic stress disorder (PTSD), people on the autism spectrum, with severe disabilities or with neurological and neuropsychiatric conditions.</p>
<p>The use of agricultural resources to improve the health and quality of life—of children and young people affected by cancer or in remission after medical treatment, of young people at risk of social exclusion—because contact with agriculture could help them to rediscover an individual and social dimension and an identity of their own as producers. Moreover, young people in difficulty could take part in the whole production chain and be accompanied towards adulthood and financial independence. Finally, social farming: productive organic, biodynamic and regenerative farming that protects the landscape, biodiversity and the soil, and provides healthy food as a means of prevention.</p>
<p class="citazione">We protect and look after the Earth, because a healthy environment and healthy food mean a better life for everyone.</p>
<p>The promotion and protection of human, civil, social and political rights, of the rights of consumers and of users of activities of general interest, of equal opportunities and of mutual-help initiatives. Charity, long-distance support, the free giving of food or products, and the giving of money, goods or services to support disadvantaged people or activities of general interest.</p>
<p><a class="vai" href="{→servizi}" hreflang="it">Our services (in Italian)</a></p>
</div>
<div class="box">
<h4>Care for nature</h4>
<p>Work and services to protect and improve the environment and to use natural resources wisely and rationally: land reclamation, hydrogeological restoration, reforestation, rewilding; creating green areas and parks to protect biodiversity.</p>
<p>Protecting and enhancing cultural heritage and the landscape; restoring unused public property and old abandoned villas.</p>
<p><a class="vai" href="{→servizi}" hreflang="it">Social farming (in Italian)</a></p>
</div>
<div class="box">
<h4>Training and outreach</h4>
<p>Training for people who work in end-of-life care, and for farmers; university, postgraduate and professional training; training and continuing education for health and medical staff and for practitioners of therapeutic and wellbeing disciplines, especially herbal and integrative medicine.</p>
<p>Cultural activities of social interest with an educational purpose; out-of-school education, to prevent early school leaving and bullying and to tackle educational poverty. Structured education and training programmes—multi-year courses, master’s programmes, specialisation schools, seminars, workshops and conferences—in medicine and therapy, social care, food education, agriculture and social farming, and the regeneration of places.</p>
<p>Productive, craft and farming workshops, residential and non-residential, where manual work and making things become therapeutic and educational tools. Cultural, artistic and recreational activities of social interest.</p>
<p><a class="vai" href="{→eventi-e-formazione}" hreflang="it">Events and training (in Italian)</a></p>
</div>
<div class="box">
<h4>Research and building the future</h4>
<p>Research into the potential of new medicinal plants and the effects of new forms of care, for example in natural settings and in the landscape; assessing the value of medical care that addresses body, mind and spirit, including through artistic or holistic practices; assessing the social impact of regeneration projects.</p>
<p>Incubating, supporting and promoting projects by other organisations that share our vision, by providing goods and services. We especially want to support the talent and determination of young people: scholarships and workshops for the ideas of the next generation, to help build the leaders and researchers of the future.</p>
<p><a class="vai" href="{→en/support-a-project}">Our projects</a></p>
</div>
</div>
<p><a class="vai" href="{→en/support-a-project}">Discover the Foundation’s projects, and how you can play your part</a></p>
<h3>Our story</h3>
{foto:ASSISI 2025|The Basilica of San Francesco in Assisi, September 2025|ritratto oro}
<p>It all began in Assisi, at Michaelmas, on 29 September 2025. A farmer and technician and a doctor found themselves there, talking about the joys and difficulties of their respective fields. They observed that both medicine and agriculture were at a moment of transition, in which much had to be done for the two disciplines to truly work in favour of the human being and for the human being. At the same time, from the needs they gathered from the people they both worked with, a request arose: to build a bridge between past and future, to help projects come to life through the possibility of giving, and to work to promote a dignified end of life. As they walked among the olive trees from the Basilica of San Francesco towards the Porziuncola, the project subtly took shape.</p>
<div class="foto-riga">
{foto:ULIVI DI ASSISI|The olive trees below the hill of Assisi|oro}
{foto:SANTA CHIARA|The Basilica of Santa Chiara|oro}
</div>
<p>After deep meditation during the Holy Nights and careful consideration, the two worked on creating a Foundation, whose statute was born on 7 January 2026. On 26 February 2026 the Fondazione La Rosa d’Oro took real shape.</p>
<h3>The founders</h3>
<p><strong>Dr Dacia Dalla Libera</strong>, President, Italian. Medical doctor, neurologist and expert in integrative medicine (Ayurveda, anthroposophic medicine); <em>quietude practitioner</em>, a role that supports people in dying, offering emotional and spiritual care to those facing the end of life or bereavement; trainer, researcher, author of scientific papers and articles for the general public.</p>
<p><strong>Elias Minotti</strong>, Vice-President, Swiss. Farmer, technician, trainer and consultant in agriculture, the agri-food sector and forestry, and in environmental, landscape and green-space management. He has worked in social reintegration and social farming.</p>
<p>To read our statute: <a class="link" href="{→documenti}" hreflang="it">the Documents page</a> (in Italian).</p>
<p class="citazione unica">Admire the Beautiful, Guard the True, Revere the Noble, Resolve on the Good.</p>
""")

# ------------------------------------------------------------ Support a project (Progetti da sostenere)
TESTI_EN["en/support-a-project"] = dict(
    sotto="The Foundation’s projects and the ones it supports, from start to completion.",
    corpo="""
<p>Here you’ll find projects raising funds to launch and sustain their work. For each one, we share what it does, what it needs, and how you can help—through a donation, a memorial fund or gift in memory, a gift in your will, or, for businesses, a share of sales or profits.</p>
<p>On this page:</p>
<ul class="stelle">
<li><strong><a class="link" href="#la-via-delle-erbe">La Via delle Erbe</a></strong> (The Way of Herbs): a social farm where medicinal plants from East and West are grown biodynamically;</li>
<li><strong><a class="link" href="#lux">Lux</a></strong>: for a more mindful and aware use of digital technology, social media and artificial intelligence, at every age;</li>
<li><strong><a class="link" href="#ponte-arcobaleno">The Rainbow Bridge</a></strong> (Il Ponte Arcobaleno): a team of a doctor, holistic therapists and volunteers who accompany people approaching the end of life in their own homes.</li>
</ul>
<h3 class="progetto" id="la-via-delle-erbe">La Via delle Erbe</h3>
{foto:LA VIA DELLE ERBE|A green meadow under the sky, with two trees at the top of the hill|cielo}
<p class="citazione">From dawn to dusk and from dusk to a new dawn: from East to West and back.</p>
<p>In Eastern medicine it is said that the human being is a reflection of the universe. Through the balance of the inner elements (the Five Elements) and of the energy channels (Nadis or Meridians), human beings keep their health and connect more easily with the fulfilment of their dharma (life mission). Similarly, in the Western anthroposophical view, the human being is an evolving being with four bodies (Physical, Etheric, Astral and the I), whose task is to redeem matter and transform it through consciousness and action in the physical world. Plants are the earthly manifestation of the forces of the planets and the constellations. In Anthroposophy and Biodynamics, as in the ancient traditional medicines, the Earth is seen as a great living organism—an organism in need of care. That care comes from the biodynamic preparations: by studying them and using them consciously, plants, especially those considered medicinal, can reconnect more easily with the macrocosmic forces (Solar, Lunar and Planetary). This awakens not only the vitality of the soil, but also the quality and effectiveness of the plants that heal human beings and their imbalances, together with healthy vegetables rich in life forces (called prana in the traditional medicines). The synergistic effects of the preparations on the plant can also be used to increase its virya (potency linked to heat and cold): in other words, to let the forces of the planet that characterises each preparation act on the nature of the plant, and so on its healing powers. The devotion that lives in the grower also affects the quality of the plant, which is part of a living farm organism.</p>
<p>Integrative and preventive medicine is growing and needs products grown in our latitudes, in healthy soil. The need to grow biodynamic medicinal plants comes from the growing demand for quality from users who are ever better informed and more aware. Recently in Europe we have faced the fact that many products from Asian plantations are polluted and uncertified, or at times unavailable because of contingent problems (for example during the Covid period).</p>
<p><strong>Project summary.</strong> This project aims to set up a farm specialised in growing, harvesting and first processing medicinal plants from different traditions, including Ayurveda, Chinese medicine and Western medicine. The aim is to create a line of remedies, herbal teas and phyto-botanical preparations of the highest quality, combining the ancient wisdom of India and China with the scientific and spiritual approach of European biodynamics. At the same time, research studies can be set up, for example to understand the effect of a preparation used rhythmically on a single crop or plant (for instance tulsi and the nettle preparation), to strengthen its effectiveness by stimulating and enhancing particular aspects and processes within it.</p>
<p><strong>Farming philosophy and method.</strong> The two disciplines meet in a deep respect for the plant as a living organism connected to cosmic and earthly forces.</p>
<p>We will select the Indian and Chinese medicinal herbs that are particularly in demand and effective in the West, as well as Western plants. The farming approach will be biodynamic, using only the biodynamic compost preparations (dandelion, chamomile, nettle, valerian, yarrow) to vitalise the soil. Sowing, tending and harvesting will strictly follow the calendar of planetary positions and zodiac constellations.</p>
<p><strong>Choice of species.</strong> The plants will be grown in dedicated plots, to respect the climate needs and the seasons of each.</p>
<p>Herbs:</p>
<ul class="stelle">
<li><strong>Tulsi</strong> (holy basil): considered an elixir of long life, the cornerstone of adaptogenic blends;</li>
<li><strong>Ashwagandha</strong> (Withania somnifera): grown for its roots, a powerful tonic for the nervous system;</li>
<li><strong>Bacopa monnieri</strong> (brahmi): a moisture-loving plant used to support cognitive function;</li>
<li><strong>Turmeric and ginger</strong>: grown under cover or in warm microclimates for their rhizomes.</li>
</ul>
<p>Anthroposophic (biodynamic) herbs:</p>
<ul class="stelle">
<li><strong>Chamomile</strong> (Matricaria chamomilla): harvested at its balsamic time in the morning, for its solar signature;</li>
<li><strong>Dandelion</strong> (Taraxacum officinale): essential for the soil preparations and for stimulating liver function;</li>
<li><strong>Yarrow</strong> (Achillea millefolium): a plant linked to the processes of sulphur and potassium in the soil and in the body;</li>
<li><strong>Nettle</strong> (Urtica dioica): an element of connection and of iron, used both as a remedy and as a biodynamic liquid fertiliser;</li>
<li><strong>Calendula and St John’s wort</strong>: solar plants par excellence, used to make healing infused oils;</li>
<li><strong>Helichrysum</strong>: a plant linked to sun and fire, “cortisone-like” and anti-allergic, good for the skin;</li>
<li><strong>Sweet flag</strong> (Acorus calamus): tonic and neuroprotective; in traditional medicine it is used as a nerve tonic against mental fatigue and to improve memory;</li>
<li><strong>Marshmallow</strong> (Althaea officinalis): emollient and soothing, it helps the respiratory system;</li>
<li><strong>White willow</strong>: a natural aspirin, anti-inflammatory and antipyretic;</li>
<li><strong>Water mint</strong>: a natural painkiller, antiseptic, carminative and antispasmodic;</li>
<li><strong>Dong quai</strong>: known as female ginseng, a hormone regulator that helps with the symptoms of menopause;</li>
<li><strong>Evening primrose</strong> (Oenothera): sedative and calming, anti-inflammatory, good for the skin;</li>
<li><strong>Astragalus</strong>: supports the immune system; immunostimulant, adaptogen and tonic;</li>
<li><strong>Rehmannia</strong>: anti-inflammatory and kidney tonic;</li>
<li><strong>Ginkgo biloba</strong>: peripheral vasodilator, good for microcirculation and neuroprotective;</li>
<li><strong>Jujube</strong>: a mild sedative, anxiolytic and digestive tonic.</li>
</ul>
<p>Berries:</p>
<ul class="stelle">
<li><strong>Goji</strong>: antioxidant, protects the eyes, liver tonic;</li>
<li><strong>Schisandra</strong>: protects the liver, adaptogenic and anti-stress, supports the male reproductive system and stamina;</li>
<li><strong>Aronia</strong>: the fruit with the highest antioxidant power in the world, protects the heart and blood vessels, immunostimulant.</li>
</ul>
<p><strong>The social farm.</strong> La Via delle Erbe is born as the Foundation’s future social farm: a place where growing medicinal plants goes together with welcoming people and working side by side.</p>
<p>Social farming uses the resources of agriculture—the land, plants, animals and the work of the seasons—to include people and accompany them in their growth. Italian law has recognised it since 2015 (Law 141/2015, art. 2) and sets out four paths: work placement for people with disabilities or disadvantages, migrants and refugees, and young people in support programmes; services for the community that develop skills and inclusion; activities that support medical, psychological and rehabilitation therapies, including through growing plants; and environmental and food education, with social and educational farms. The Third Sector Code lists it among the activities of general interest.</p>
<p>The Foundation’s statute lists it among its aims (art. 3), alongside organic, biodynamic and regenerative farming to protect the landscape, biodiversity and the soil and to produce healthy food. It provides for farm workshops in which manual work becomes a therapeutic and educational tool, and for training in agriculture and social farming.</p>
<p>Some members of the Foundation work in social farming and know its value from direct experience: those who take part learn a trade, find a rhythm and a community, and at the same time the farm opens up to the local area and its people, building a bridge of collaboration and help.</p>
<p>A medicinal plant farm lends itself well to this: it needs care, attention and many hands, both strong and gentle; it follows the seasons and offers different tasks, from sowing to harvesting, from drying to preparing herbal teas. Alongside the growing, work programmes, workshops, educational activities and training can develop.</p>
<p>How and on what scale the social farm will work will depend on you and on the dedicated fundraising, and on the farm and the land that can be bought and their size. It is also possible that the social farm may live at the same time on several connected plots in different places.</p>
{se-stripe}<p><a class="invia" href="{stripe-progetto:la-via-delle-erbe}" target="_blank" rel="noopener">Support La Via delle Erbe</a></p>
<p class="nota">You choose the amount, and the donation goes to this project. For a bank transfer use the details on the <a class="link" href="{→en/donate}">Donate</a> page, with the reference “La Via delle Erbe”.</p>
{/se-stripe}{senza-stripe}<p>To support it, give by bank transfer, with the details on the <a class="link" href="{→en/donate}">Donate</a> page and the reference “La Via delle Erbe”.</p>
{/senza-stripe}<h3 class="progetto" id="lux">Lux: living in the digital world, rediscovering the real one</h3>
{foto:LUX MARCHIO|The Lux logo, a project of Fondazione La Rosa d’Oro ETS|ritratto}
<p>Lux is the Foundation’s project to teach a more mindful use of digital technology (social media, games, artificial intelligence).</p>
<p>It is useful for people of every age, starting with the youngest: they cannot be denied access to the digital world, but they can be helped to use it in a healthier and more critical way. Contrary to what many think, though, the “dangers” and the misuse of digital technology are not only a teenage issue: they also concern people between 50 and 80. That is why we want to contribute, through courses, to <em>media literacy</em>—the ability to find one’s way among complex services, recognise fake news and avoid online scams (such as bank phishing or fake messages)—so as to avoid the skills gap (the <em>digital divide</em>) that makes the virtual world not only less inclusive, but a source of stress.</p>
<p>With a group of experts in the field, we would like to help you form an informed opinion about AI and its social and ethical implications, starting from its history and development, so as to make sound forecasts about its future path. And, depending on your needs, you can learn what neuroscience knows today about the implications of AI for learning and for our cognitive faculties.</p>
<p>We believe technology is a precious resource, but only when balanced by authentic experiences: that is why the Foundation’s programme values manual work, nature, slow rhythms and real encounters.</p>
<p>Donations to Lux go into a Foundation fund with separate accounts, so that they remain traceable. Every donation lights a symbolic light, with no prizes, rankings or requests to give again. You give through the dedicated website, <a class="link" href="https://lux.larosadoro.org/" rel="noopener" hreflang="it">lux.larosadoro.org</a> (in Italian), where you will find all further information.</p>
<p><a class="invia" href="https://lux.larosadoro.org/" rel="noopener" hreflang="it">Support Lux</a></p>
<p>If you are an expert in the field (psychologist, university lecturer, computer scientist, trainer with an interest in social issues), <a class="link" href="mailto:segreteria@larosadoro.org">write to us</a> about a possible collaboration: we are open to conversations and exchanges.</p>
<h3 class="progetto" id="ponte-arcobaleno">The Rainbow Bridge: end-of-life care at home</h3>
{foto:PONTE ARCOBALENO|A double rainbow over the lake, between the mountains|cielo}
<p><strong>Who it is for.</strong> This project is designed to support and accompany people approaching the end of life who freely choose to live this passage in their own home.</p>
<p><strong>Aim.</strong> To bring a multidisciplinary team into the home at the end of life, caring for body, soul, and spirit. The team includes a doctor, holistic therapists, and trained volunteers, visiting people in the final stages of illness—from the months or weeks before death through the moment of passing. Through this project, the Foundation covers the cost of the professionals.</p>
<p><strong>What the support consists of.</strong> The team cares for the emotional, existential, and spiritual needs of people and their families as they face the end of life. They welcome everyone—of any faith or none—helping each person find peace, meaning, and a calm, dignified close to life.</p>
<p>The team shapes its approach around each person’s values, easing physical, emotional, social, and spiritual distress. Support often includes:</p>
<ul>
<li>Helping patients share their story, the biography of their life, reflect on what gives meaning to their existence and decide how they wish to be remembered.</li>
<li>Reconciliation and a return to peace with those around them: encouraging conversations aimed at resolving unfinished emotional business.</li>
<li>Massage to give comfort and help letting go (for example the ‘M’ Technique® or Ayurvedic hand treatment).</li>
<li>Comforting rituals and practices, in particular meditation, mindfulness, prayer or music therapy.</li>
<li>Advising families on the traditions to follow after death.</li>
<li>Helping patients express their ideal, spiritual and practical values, including through advance healthcare directives (<a class="link" href="{→lasciti/la-liberta-del-come}" hreflang="it">DAT</a>, in Italian), so that the medical team and the family can guide end-of-life decisions in line with the patient’s personal beliefs.</li>
</ul>
<p>Unlike spiritual care in hospital, spiritual care at home is woven into the rhythm of daily life, with:</p>
<ul>
<li>Scheduled home visits. A team member, on a rota or as needed, visits the patient regularly (weekly or every two weeks) to be with them, listen to them and offer emotional support. Or simply to read them a book or a poem.</li>
<li>Support at times of crisis and transition. The teams are usually on call during the final stages of illness or if health suddenly worsens, to offer immediate comfort, prayer or a discreet presence for the family.</li>
<li>Support and guidance for carers. Since people caring for a family member at home often go through intense tiredness and isolation, the spiritual care specialists set aside time to check on the family’s emotional and spiritual resilience.</li>
<li>Personalising the patient’s space—with meaningful photographs, objects and books, their favourite music, relaxing scents, sacred images or suitable colours and other sacred objects, and cleaning if needed—to create a calm, clean refuge within the walls of home.</li>
<li>If needed, the team can also take care of the patient’s nourishment, physical but above all of soul and spirit.</li>
</ul>
{se-stripe}<p><a class="invia" href="{stripe-progetto:ponte-arcobaleno}" target="_blank" rel="noopener">Support the Rainbow Bridge</a></p>
<p class="nota">You choose the amount, and the donation goes to this project. For a bank transfer use the details on the <a class="link" href="{→en/donate}">Donate</a> page, with the reference “Ponte Arcobaleno”.</p>
{/se-stripe}{senza-stripe}<p>To support it, give by bank transfer, with the details on the <a class="link" href="{→en/donate}">Donate</a> page and the reference “Ponte Arcobaleno”.</p>
{/senza-stripe}<div class="invito">
<p>Would you like to help?</p>
<p>The Rainbow Bridge is looking for more hands and more hearts to work with it. Are you a doctor, a nurse, a healthcare assistant or a therapist experienced in end-of-life care, or would you like to get involved as a volunteer? Tell us about yourself and <a class="link" href="mailto:segreteria@larosadoro.org">write to us</a>. If you feel you need the right tools before you start, email <a class="link" href="mailto:pontearcobaleno@larosadoro.org">pontearcobaleno@larosadoro.org</a> or see the <a class="link" href="{→eventi-e-formazione/formazione-accompagnamento}" hreflang="it">training page</a> (in Italian).</p>
</div>
<div class="invito">
<p>Do you need support?</p>
<p>Don’t face this alone. If right now you are the one who needs a friendly presence beside you, for yourself or for someone you love, visit the page <a class="link" href="{→in-memoria/io-sono-qui-per-te}" hreflang="it">Io sono qui per te</a> (I am here for you, in Italian) or email <a class="link" href="mailto:pontearcobaleno@larosadoro.org">pontearcobaleno@larosadoro.org</a>.</p>
</div>
<p>More projects to support will be presented in this section as they are ready. In the meantime you can support the Foundation and its projects from the <a class="link" href="{→en/donate}">Donate</a> page.</p>
""")

# ------------------------------------------------------------ Partners (Partnership)
TESTI_EN["en/partners"] = dict(
    sotto="Who we work with, and how.",
    corpo="""
<p>Fondazione La Rosa d’Oro does not do everything on its own, and does not want to. Much of what its statute asks of it passes through people and organisations who can do it better than we can: professional firms, businesses, institutions, associations, people who work in care, in the social field and on the land.</p>
<p>With them we look for a relationship that goes both ways. We point each other to the people who can find help on the other side, we work together on projects, and those who believe in our work can name the Foundation as the beneficiary of a donation or a legacy.</p>
<h3>A related organisation: Orizzonti Celesti</h3>
<p>The Associazione Orizzonti Celesti is an organisation separate from the Foundation, based in Switzerland, which works on the Swiss side.</p>
<h3>The network we are building</h3>
<p>The Foundation was born in 2026 and its network is taking shape more and more: we are meeting other social organisations, notaries’ and law firms and businesses, because for us working together on such important matters is essential. You can already see some of them below.</p>
<p>If you are an association or a non-profit organisation, or a self-employed professional with a social purpose, <a class="link" href="mailto:segreteria@larosadoro.org">write to us</a>. The possibilities are not only for volunteering, but also for active work, after an introductory meeting.</p>
<p>To become a partner, go through the door for your category (in Italian): <a class="link" href="{→professionisti}" hreflang="it">For professionals</a>, <a class="link" href="{→aziende-e-istituzioni/aziende}" hreflang="it">For businesses</a>, <a class="link" href="{→aziende-e-istituzioni/istituzioni}" hreflang="it">For institutions</a>.</p>
<h3>Our partners</h3>
<h4>Social organisations</h4>
<ul class="stelle">
<li><a class="link" href="https://libellulenelcuore.com/" rel="noopener" hreflang="it">Libellule nel cuore</a> (Dragonflies in the heart): a free, non-profit project of the Fondazione Maurizio Fragiacomo ETS that helps children and teenagers cope with grief after losing someone they love, through dedicated and attentive professional support. The foundation’s psychologists have acquired the know-how of Grief Encounter, one of the most respected British organisations, founded in 2003 by Dr Shelley Gilbert MBE. The organisation’s outlook is secular and embraces all cultures and traditions in their uniqueness.</li>
</ul>
<h4>Professionals</h4>
<ul class="stelle">
<li><a class="link" href="https://actonotai.it/" rel="noopener" hreflang="it">Notary Fabio Franco</a> and his associated practice, in Milan, Monza and Caravaggio: inheritance, family law, non-profit organisations. The Foundation was established by a deed drawn up by him on 26 February 2026.</li>
</ul>
<h4>Trainers</h4>
<ul class="stelle">
<li><a class="link" href="https://quietude.support/" rel="noopener">Quietude®</a>: spiritual support for people going through dying, and training for those who offer it, in the United Kingdom. From its founder, Annie Blampied-Radojćin, and its teachers, <a class="link" href="{→eventi-e-formazione/formazione-accompagnamento}#quietude-italia-2027" hreflang="it">Quietude Italia</a> was born together with us.</li>
</ul>
<p><a class="vai" href="mailto:segreteria@larosadoro.org">Write to us</a></p>
""")

# ------------------------------------------------------------ Donate (Dona): testo di Claude, tradotto da Dona, letto da Dacia l’8.12
# Due righe in più rispetto all’italiano, da vedere con Elias: per chi paga le tasse fuori dall’Italia, e la ricevuta in italiano.
TESTI_EN["en/donate"] = dict(
    sotto="What you give becomes tended land, care, accompaniment.",
    corpo="""
<p>You can support the Foundation as a whole, so that your gift goes where it is most needed, or choose an area: medicine and care, agriculture, social projects, the end of life. You can also give in memory of a loved one.</p>
{se-stripe}<h3>By card or PayPal</h3>
<p>You can give by credit or debit card, PayPal, Apple Pay or Google Pay: you choose how on the Stripe page, where you can also name an area or the person you wish to remember. Your card and PayPal details never pass through our website.</p>
{senza-mensile}<p><a class="invia" href="{stripe}" target="_blank" rel="noopener">Give by card or PayPal</a></p>
<p>You give once and choose the amount, from 5 to 5,000 euros; for larger amounts please use the bank transfer below.</p>
{/senza-mensile}{se-mensile}<p><a class="invia" href="{stripe}" target="_blank" rel="noopener">Give once</a></p>
<p>For a single donation you choose the amount, from 5 to 5,000 euros; for larger amounts please use the bank transfer below.</p>
<p>If you would like to be with us every month, with a gift that returns like the seasons, choose how much:</p>
{mensili}
<p>You can stop whenever you like, by yourself, from your <a class="link" href="{portale}" target="_blank" rel="noopener">monthly donation page</a> on Stripe: enter the email address you used when you gave, and you will receive a link to sign in.</p>
{/se-mensile}<p class="nota">If you pay taxes in Italy, on the payment page you can add your codice fiscale (Italian tax code), optional, so that the donation already appears in your pre-filled tax return. Details in the <a class="link" href="{→en/privacy-policy}#codice-fiscale">privacy policy</a>.</p>
<p>Giving from Switzerland? On the Stripe page choose EUR: you avoid Stripe’s currency conversion fee, although your bank may charge its own.</p>
{/se-stripe}<h3>By bank transfer</h3>
<p>A bank transfer is the most direct way, and the one we recommend for larger gifts.{senza-mensile} If you would like to be with us every month, with a gift that returns like the seasons, you can ask your bank for a standing order.{/senza-mensile}</p>
<div class="coordinate">
<p><strong>Account holder</strong><br>Fondazione La Rosa d’Oro ETS</p>
<p><strong>IBAN</strong><br><span class="iban"><span>IT49 I032 6801 6030</span> <span>5295 8935 160</span></span></p>
<p><strong>BIC</strong><br>SELBIT2BXXX</p>
<p><strong>Payment reference</strong><br>“Donation”, or “Donation for medicine”, “for agriculture”, “for social projects”, “for the end of life”, or “In memory of” with the person’s name.</p>
</div>
<h3>Receipts and tax relief</h3>
<p>If you pay taxes in Italy, donations to the Foundation can be claimed in your tax return (art. 83 of the Third Sector Code). As an individual you choose one of two routes, the same for all donations of this kind made in the year: a tax credit of 30% of what you gave, on up to 30,000 euros a year, or a deduction from your income of up to 10% of the income you declare. A company deducts the donation from its income, also up to 10%.</p>
<p>The payment must be traceable, not in cash: keep its receipt. {se-ricevute}If you give by card or PayPal on the Stripe page, the Foundation’s receipt reaches you by email, in Italian, 37 days after each donation{se-mensile}, monthly ones included{/se-mensile}, at the address you entered on the Stripe page. If you give by bank transfer and also need{/se-ricevute}{senza-ricevute}If you also need{/senza-ricevute} a receipt from the Foundation, <a class="link" href="mailto:segreteria@larosadoro.org">write to us</a> with your name, address and tax code.</p>
<p>If you pay taxes in another country, whether you can deduct a gift to an Italian charity depends on the rules of your country: please ask your tax adviser.</p>
<h3>If you live in Switzerland</h3>
<p>If you live in Switzerland and want to deduct your donation from your taxes, <a class="link" href="mailto:segreteria@larosadoro.org">write to us</a>.</p>
<h3>Other ways to support us</h3>
<p>These pages are in Italian for now:</p>
<ul class="stelle">
<li>the <a class="link" href="{→cinque-per-mille}" hreflang="it">5 per mille</a>, with a signature on your Italian tax return;</li>
<li>a <a class="link" href="{→lasciti}" hreflang="it">legacy</a> in your will;</li>
<li>a donation in memory of someone, with the <a class="link" href="{→in-memoria/fondo-di-memoria}" hreflang="it">memorial fund</a>;</li>
<li>a <a class="link" href="{→dona/regali-solidali}" hreflang="it">solidarity gift</a>, for Christmas or another occasion, with a card for the person who receives it;</li>
<li><a class="link" href="{→dona/bomboniere-solidali}" hreflang="it">solidarity favours</a>: instead of the traditional favours for a wedding, a christening or a communion, a parchment to print for your guests;</li>
<li>if you run a business, <a class="link" href="{→aziende-e-istituzioni/aziende}" hreflang="it">a share for the common good</a>.</li>
</ul>
""")

# ------------------------------------------------------------ Privacy policy (Informativa sulla privacy, 9.12.2026)
# La traduzione dell’informativa italiana (TESTI["privacy"]): stessi gettoni, stesso contenuto. Se cambia l’italiana, si cambia anche questa.
TESTI_EN["en/privacy-policy"] = dict(
    sotto="How we handle your data, in plain words.",
    corpo="""
<p>This page explains what data we collect when you visit the website, write to the Foundation, ask for its news, dedicate a remembrance, present a project to us, send us your application or make a donation, and what data we use when we are the ones who write to you first; why we collect it, how long we keep it and what your rights are. It is written to be read, not just to be published: if anything is unclear, write to us.</p>

<h3>Who the controller is</h3>
<p>The data controller is <strong>Fondazione La Rosa d’Oro ETS</strong>, with registered office at Via Bianca di Savoia 17, 20122 Milan, Italy, registered in the Single National Register of the Third Sector (RUNTS, section g, no. 170120), tax code and VAT number 14629350969. For any question about your data, write to <a class="link" href="mailto:segreteria@larosadoro.org">segreteria@larosadoro.org</a>. The Foundation has not appointed a data protection officer: the law does not require one for an organisation whose processing is of this size.</p>

<h3>When you visit the website</h3>
<p>The website is made only of static pages. {senza-google}It does not use cookies, traffic analysis tools or content embedded from third parties, and it does not store anything in your browser{se-turnstile}, except for the check against automated programs when you write in a form, which we describe below{/se-turnstile}.{/senza-google}{se-google}It does not use content embedded from third parties and, without your permission, it does not use cookies or traffic analysis tools: it stores in your browser only the choice you make on the cookie banner{se-turnstile}, as well as the check against automated programs when you write in a form{/se-turnstile}, as we explain below.{/se-google} The fonts are hosted on our own servers. {senza-google}The only data collected automatically{/senza-google}{se-google}Without your permission, the only data collected automatically{/se-google} is in the technical logs of the service that hosts the pages, GitHub Pages: GitHub records the IP address of visitors to protect the service from abuse, and processes it as an independent controller, under its own <a class="link" href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">privacy statement</a>. The Foundation does not see these logs. The <a class="link" href="{→en/cookie-policy}">cookie policy</a> also covers this.</p>
{se-turnstile}<p>When you start writing in a form on the website, the page loads <strong>Turnstile</strong>, the Cloudflare check (Cloudflare, Inc., United States) that tells people apart from automated programs sending spam. Turnstile does not read what you write: it looks at some technical data about the connection and the browser, such as the IP address and the type of browser, and stores in the browser a piece of technical data that it needs only for this check, not to track you or for advertising. Cloudflare processes this data on behalf of the Foundation and, to improve the detection of automated programs, as an independent controller, under its privacy notice for Turnstile, the <a class="link" href="https://www.cloudflare.com/turnstile-privacy-policy/" rel="noopener">Turnstile Privacy Addendum</a>. The legal basis is our legitimate interest in protecting the forms from spam and in not sending emails to people who did not ask for them. Until you write in a form, no page of the website connects to Cloudflare.</p>
{/se-turnstile}{se-google}<p>If you accept cookies on the banner, the page loads <strong>Google Analytics</strong> (Google Ireland Limited, Ireland), which we use to know how many people visit the pages and how many of those who arrive from our ads on Google then donate, write to us, sign up for the news, or download the advance healthcare directive (DAT) form or the guide to making a will. When you come back from the Stripe page after a donation, it counts that a donation was made, without the amount or your name. Google Analytics stores some cookies in the browser and receives the technical data of the visit, with a code that recognises the same browser on later visits; it does not receive your name, your email address, what you write in the forms or the codes in the links of our emails, and it never starts in the garden of remembrance. Google processes this data on behalf of the Foundation and, when it links it to clicks on our ads to measure them, also as an independent controller. The legal basis is your consent, which you can withdraw at any time from “Cookie preferences”, at the bottom of every page. The details are in the <a class="link" href="{→en/cookie-policy}">cookie policy</a>.</p>
{/se-google}
<h3>When you write to us</h3>
<p>From the form on the <a class="link" href="{→contatti}" hreflang="it">Contacts</a> page (in Italian) we receive your name, your email address, your message and the page of the website from which you opened the form. We use them only to reply to you. The legal basis is the relationship you ask us to start and our legitimate interest in replying to people who write to us. Messages end up in a Foundation spreadsheet, which only the people responsible for replying can see. We keep them for up to three years after our reply, and longer only if a relationship with the Foundation comes out of it. The same applies to the messages you send us by email.</p>
<h3>When you ask for our news</h3>
<p>You can ask for the Foundation’s news from the “Restiamo in contatto” (Let’s keep in touch) box, which you find above the footer of every page of the Italian site, with the button that appears after you send a dedication in the garden of remembrance, or by ticking the box in the Contacts form, in the projects form or in the form for donating to Lux, on <a class="link" href="https://lux.larosadoro.org/" rel="noopener" hreflang="it">lux.larosadoro.org</a>. From the box and from the garden button we receive only your email address, with the page from which you sign up. From Lux we receive only the address, and only after the donation has gone through. The news tells about the Foundation’s activities and does not ask you to donate. We send you an email to confirm that the address is yours, and we write to you only after you confirm. Together with your consent we keep the date of confirmation and the version of the text you accepted. The legal basis is your consent, which you can withdraw at any time by yourself: the link to unsubscribe is in the confirmation email and at the bottom of every news email. You can also send us a line at <a class="link" href="mailto:segreteria@larosadoro.org">segreteria@larosadoro.org</a>.</p>

<h3>When you present a project to us</h3>
<p>From the <a class="link" href="{→progetti/presenta-il-tuo-progetto}" hreflang="it">Presentaci il tuo progetto</a> form (Present your project, in Italian) we receive the name of the project, its stage and what it does, what it needs and the link to a document, if you leave one, together with your name, the organisation or group you indicate and your email address. Everything goes into the Foundation’s spreadsheet, which only the people in charge can see. We use this data only to read the proposal, assess it and reply to you. The legal basis is your request that we assess the project. We keep it for the length of the assessment and for up to three years after our reply; if the project becomes one of those we support, for the length of the relationship. Do not include data about other people in the proposal without their consent.</p>

<h3>When you send us your application</h3>
<p>From <a class="link" href="{→lavora-con-noi}" hreflang="it">Lavora con noi</a> (Work with us, in Italian) you can send us your CV and a cover letter, to work with the Foundation or as a volunteer. We use them only to assess the application and to reply. For CVs sent on your own initiative the law does not require consent (art. 111-bis of the Italian Personal Data Protection Code, Legislative Decree 196/2003). Write only what is needed: do not put data about your health, opinions or religion in your CV unless it is necessary. We keep applications for three years, because they often turn out to be useful for a later opportunity; longer only if a collaboration comes out of it. If you want us to delete yours earlier, a line is enough.</p>

<h3>When you dedicate a remembrance in the garden</h3>
<p>In the <a class="link" href="{→in-memoria/giardino-dei-ricordi}" hreflang="it">garden of remembrance</a> (in Italian) you choose an image and write the name of a person who has died, with an optional dedication. You also leave us your name and your email address, which we use only to send you the link with which you can remove it, to reply to you or to ask you something about the dedication. After you send it we ask whether you would also like to receive the Foundation’s news: you are signed up only if you tap “Sì, iscrivimi” (Yes, sign me up), and what is written under “When you ask for our news” applies. Everything goes into the Foundation’s spreadsheet, which only the people in charge can see; the name and the dedication enter the garden after we have read them. We publish the name of the person remembered and the dedication, never your contact details. The legal basis is your consent, which you give by ticking the box in the form, with the statement that you are a family member or in any case a person entitled to remember them.</p>
<p>In Italy the data of people who have died has its own protection (art. 2-terdecies of the Italian Personal Data Protection Code): anyone with an interest of their own, or acting for family reasons deserving protection, can ask for its removal. You can remove your dedication at any time, from the link we send you by email. To remove one about a loved one written by someone else, write to <a class="link" href="mailto:segreteria@larosadoro.org">segreteria@larosadoro.org</a>. The garden pages are not offered to search engines for indexing.</p>

<h3>When you make a donation</h3>
<p>You can donate by card, with PayPal or by bank transfer. Card payments, including Apple Pay or Google Pay, and PayPal are chosen on the pages of <strong>Stripe</strong> (Stripe Payments Europe, Limited, Ireland), where the payment takes place: our website does not see or keep your card or account details. The Foundation receives your name, your email address, the amount, the date, the area or the person you indicate and, if you pay by card, the type and country of the card with its last four digits.{se-mensile} If you donate every month, Stripe keeps the payment method you chose for the following months’ charges, until you stop.{/se-mensile} If you choose PayPal, <strong>PayPal</strong> (PayPal (Europe) S.à r.l. et Cie, S.C.A., Luxembourg) processes your account details as an independent controller, under its own <a class="link" href="https://www.paypal.com/it/legalhub/paypal/privacy-full" rel="noopener">privacy statement</a>; the same applies to the other payment methods offered on the Stripe page, such as Satispay or Amazon Pay, each under its own rules.</p>
<p>With a bank transfer we receive the data your bank sends with the payment: the name, the account it comes from, the amount, the date and the payment reference. Those who already donate every month from their PayPal account, with the PayPal button that used to be on this website, continue that way until they stop: for these donations from the PayPal account we receive the name, the email address, the amount and the date.</p>
<p>The legal basis is the donation relationship you choose to start and the legal obligations that follow from it for the Foundation, in particular keeping the accounts and reporting on fundraising, as required of Third Sector organisations.</p>
<p>People giving from Switzerland who want to deduct the donation from their taxes give to the <strong>Associazione Orizzonti Celesti</strong>, in Bellinzona: an organisation separate from the Foundation, which receives your data with the bank transfer, as an independent controller and under its own rules. Orizzonti Celesti passes on to the Foundation your name and the contact details you left with it, so that we can thank you and report on how the donation was used: we use them only for this. When we thank you, we ask whether you would like to receive the news of the Foundation, of Orizzonti Celesti or of both; if you also choose Orizzonti Celesti, we pass your choice on to it. The legal basis is our legitimate interest in thanking those who support our activities and in reporting back to them; for the news, your consent.</p>

<h3>The receipt and the codice fiscale</h3>
<p>Donations to the Foundation give the right to a tax credit or a tax deduction in Italy (art. 83 of the Third Sector Code). {se-ricevute}If you donate by card or with PayPal on the Stripe page, the receipt reaches you by email by itself 37 days after each donation. It is prepared by the Foundation’s receipt system, the same one Lux uses, with the payment data it receives from Stripe: the name, the email address, the amount, the date, the payment method and reference and the choices you made on the Stripe page. If you donate by bank transfer, to{/se-ricevute}{senza-ricevute}To{/senza-ricevute} issue the receipt you need we ask you separately for your codice fiscale (the Italian tax code), together with your name and address: the receipt is our obligation, not a condition of the payment. The legal basis is a legal obligation. Receipts and accounting documents are kept for <strong>ten years</strong>, the period required for accounting records.</p>
<p id="codice-fiscale"><strong>If you enter your codice fiscale.</strong> On the payment page there is an optional field for the codice fiscale. If you fill it in, the Foundation reports the donation to the Agenzia delle Entrate (the Italian Revenue Agency), with your codice fiscale, so that you find it already in your pre-filled Italian tax return. If you do not, the donation and the receipt stay the same. The codice fiscale, with the name, the amount and the date of the donation, is received by the Agenzia delle Entrate, as an independent controller, and seen by the firm that keeps the Foundation’s accounts and prepares the report. The legal basis is your consent (Article 6(1)(a) of the GDPR). You can withdraw it at any time by writing to <a class="link" href="mailto:segreteria@larosadoro.org">segreteria@larosadoro.org</a>: from then on we no longer report your codice fiscale and we delete it. Withdrawing does not affect reports already made. We keep it as long as the donation data, until you withdraw your consent.</p>

<h3>When we write to you</h3>
<p>We may write to those who have donated to thank them and to report on how their gift was used. On that occasion we ask whether you would also like to receive news about the Foundation’s activities: we send it only if you say yes, and you can withdraw your consent at any time, from the link at the bottom of every news email or with a line in reply.</p>

<h3>When we write to you first</h3>
<p>To some professional firms, businesses, organisations and associations that do not know us yet, we write a letter proposing a collaboration: mutual referrals, meetings, joint projects. We use only public professional data, that is the name, the role and the address of the firm or office, taken from its website, from a professional roll or from a public register, and in the letter we say where we took them from. We keep them in a Foundation spreadsheet, on Google Workspace, which only the people in charge can see. The legal basis is our legitimate interest in making the Foundation known to those who work in the same fields (Article 6(1)(f) of the GDPR): we have assessed it in writing, and the assessment can be requested from our office.</p>
<p>We write only once, by post. We do not use this data to ask for donations, we do not put it on mailing lists and we do not give it to anyone. If you do not reply, we delete it after twelve months; if you reply, the rules for the messages you send us apply. You can object at any time with a line to <a class="link" href="mailto:segreteria@larosadoro.org">segreteria@larosadoro.org</a>: we delete the data and keep only the name and the date of the request, so as not to write to you again. We send emails only to people who already know us or have asked us to, and to newsrooms at the address they publish for the press.</p>

<h3>Who processes the data with us</h3>
<p>Besides the people of the Foundation, your data is processed by some providers, each for its own part:</p>
<ul>
<li><strong>GitHub</strong> (GitHub, Inc., United States) hosts the pages of the website and keeps their technical logs as an independent controller, as said above;</li>
<li><strong>Google</strong>, with Google Workspace, the service the Foundation uses for email and documents, on behalf of the Foundation: it receives email, the messages from the Contacts form, the garden dedications, the projects submitted and the requests for news, keeps them in the Foundation’s spreadsheet and lets us know by email. When you send a form, your browser sends it directly to this service;</li>
{se-turnstile}<li><strong>Cloudflare</strong> checks with Turnstile that whoever writes in a form is a person, as said above;</li>
{/se-turnstile}{se-google}<li><strong>Google</strong>, with Google Analytics, if you accept it: it measures the visits and the actions that matter for our ads, as said above;</li>
{/se-google}<li><strong>Stripe</strong> handles card and PayPal payments{se-mensile} and monthly donations{/se-mensile} on behalf of the Foundation; for some purposes of its own, such as preventing fraud and money laundering, it processes them as an independent controller, under its own <a class="link" href="https://stripe.com/privacy" rel="noopener">privacy policy</a>;</li>
{se-ricevute}<li><strong>Vercel</strong> (Vercel Inc., United States), <strong>Supabase</strong> (Supabase Pte. Ltd., Singapore) and <strong>Resend</strong> (Plus Five Five, Inc., United States) run, on behalf of the Foundation, the receipt system for card and PayPal donations: Vercel hosts it, Supabase stores its data and Resend sends the emails;</li>
{/se-ricevute}<li><strong>PayPal</strong> processes your account details, if you choose it on the Stripe page or if you donate every month from your PayPal account, as an independent controller, as said above;</li>
<li>the Foundation’s <strong>bank</strong>, for bank transfers.</li>
</ul>
<p>We do not sell, transfer or disclose your data. We may pass it on only to those the law requires us to: for example to the accountant and to the supervisory bodies, for keeping the accounts and the annual report.</p>

<h3>Outside the European Union</h3>
<p>GitHub processes the technical logs in the United States and participates in the EU-U.S. Data Privacy Framework (Commission Implementing Decision (EU) 2023/1795). Google may also process data outside the European Union, in particular in the United States: the transfer is covered by the Data Privacy Framework, in which Google LLC participates, and by the standard contractual clauses in the Google Workspace data processing agreement. Stripe may transfer payment data to Stripe, LLC, in the United States, which participates in the Data Privacy Framework. {se-turnstile}Cloudflare may also process the data of the form check in the United States, and participates in the Data Privacy Framework. {/se-turnstile}{se-google}Google Analytics data may also go to the United States, covered by the Data Privacy Framework, in which Google LLC participates. {/se-google}{se-ricevute}The receipt system works in Europe, with its software and storage in Frankfurt and its emails sent from Ireland; Vercel, Supabase and Resend are however based outside the European Union, and the transfers are covered by the standard contractual clauses and, for Resend, also by the Data Privacy Framework. {/se-ricevute}PayPal, as an independent controller, is itself responsible for the safeguards on transfers, described in its privacy statement. Switzerland, where Orizzonti Celesti is based, is recognised by the European Commission as a country that protects data adequately.</p>

<h3>How long</h3>
<ul>
<li>technical logs of the website: kept by GitHub, for as long as security requires, under its own rules;</li>
{se-google}<li>visit data in Google Analytics, if you accept it: cookies for up to six months from the last visit, detailed data for two months;</li>
{/se-google}<li>messages from the Contacts form and by email: up to three years after our reply, and longer only if a relationship with the Foundation comes out of it;</li>
<li>projects submitted: for the length of the assessment and up to three years after our reply; if the project becomes one of those we support, for the length of the relationship;</li>
<li>applications: three years, longer only if a collaboration comes out of it; less, if you ask us;</li>
<li>professional data of people who receive a letter from us without knowing us: twelve months, if they do not reply; if they object, only the name and the date of the request;</li>
<li>dedications in the garden: as long as the page stays online, or until you remove yours or ask for its removal; your contact details, for the same time;</li>
<li>donation data, receipts and accounting documents: ten years;</li>
<li>consent to receive news: until you withdraw it.</li>
</ul>

<h3>Your rights</h3>
<p>You can ask us at any time to know what data we hold about you, to correct it, to delete it, to restrict its use, to object to its processing, and to receive it in a machine-readable format; you can withdraw a consent you gave us, without affecting what was done before. To stop receiving the news, or to remove a dedication you wrote, the links in our emails are enough; for everything else, a line to <a class="link" href="mailto:segreteria@larosadoro.org">segreteria@larosadoro.org</a> is enough. If you believe your data is being processed improperly, you can turn to the Italian Data Protection Authority, the Garante per la protezione dei dati personali (<a class="link" href="https://www.garanteprivacy.it" rel="noopener">garanteprivacy.it</a>).</p>

<h3>If you are under fourteen</h3>
<p>The website is not aimed at children and deals with subjects concerning loss and the end of life. The forms are for people aged at least fourteen; for younger children, the involvement of whoever holds parental responsibility is required (art. 2-quinquies of the Italian Personal Data Protection Code).</p>

<h3>This policy</h3>
<p>It was last updated on {informativa-data}, and it will be updated again when something changes: for example if we add a new way to donate or a new provider. The date of the latest update will always be shown here.</p>
""")

# ------------------------------------------------------------ Cookie policy (Informativa sui cookie, 9.12.2026)
TESTI_EN["en/cookie-policy"] = dict(
    sotto="{senza-google}This website does not use cookies. Here is what that means.{/senza-google}{se-google}What the website stores in your browser, and what it stores only if you want it to.{/se-google}",
    corpo="""
{senza-google}<p>This website is made only of static pages and <strong>does not use cookies or other tracking tools</strong>, and it does not store anything in your browser{se-turnstile}, except for the technical data of the check against automated programs, when you write in a form{/se-turnstile}. That is why there is no banner to accept: the guidelines of the Italian Data Protection Authority (decision no. 231 of 10 June 2021) require one only from those who use cookies or tracking tools that are not needed for the website to work.</p>
<p>We do not use traffic analysis systems, or content embedded from third parties such as videos, maps or social media buttons. The fonts are hosted on our own servers, so nobody else knows that you are reading these pages.</p>
{/senza-google}{se-google}<p>This website is made only of static pages. <strong>Without your permission it does not use cookies or other tracking tools</strong>: it stores in your browser only the choice you make on the cookie banner{se-turnstile} and, when you write in a form, the technical data of the check against automated programs{/se-turnstile}. It does not embed content from third parties such as videos, maps or social media buttons, and the fonts are hosted on our own servers.</p>
<h3>Google Analytics, only if you accept it</h3>
<p>When you open the website for the first time, a banner appears with two buttons, “Accept” and “Decline” (“Accetta” and “Rifiuta” on the Italian pages). If you accept, the page loads <strong>Google Analytics</strong>, the Google service we use to know how many people visit the pages, where they come from and how many of those who arrive from our ads on Google then donate, write to us, sign up for the news, or download the advance healthcare directive (DAT) form or the guide to making a will. It helps us understand whether the ads really help people looking for what we do.</p>
<p>Google Analytics stores some cookies in the browser, whose names begin with “_ga” and, for ads, with “_gcl”, and sends Google the data of the visit: the pages you open, the type of browser and device, the area you connect from, the page you come from, the ad’s marker if you arrive from an ad, and a code that recognises the same browser on later visits. When you come back from the Stripe page after a donation, it counts that a donation was made, without the amount or your name. We do not give it your name, your email address, what you write in the forms or the codes in the links of our emails. We have turned off personalised advertising and the signals that link visits to your Google account. In the garden of remembrance Google Analytics never starts.</p>
<p>Google Analytics cookies last at most six months from the last visit, and the detailed data of the visits stays in Google Analytics for two months. Google (Google Ireland Limited, Ireland) processes it on behalf of the Foundation; when it links it to clicks on our ads to measure them, it also processes it as an independent controller, under its own rules: <a class="link" href="https://policies.google.com/technologies/partner-sites?hl=en" rel="noopener">how Google uses information from sites that use its services</a>. Google may also process it in the United States, and Google LLC participates in the EU-U.S. Data Privacy Framework. The legal basis is your consent (art. 122 of the Italian Personal Data Protection Code and Article 6 of the General Data Protection Regulation).</p>
<h3 id="preferenze">Changing your mind</h3>
<p>You can change your choice whenever you like: tap “Cookie preferences” at the bottom of any page and the banner appears again. If you withdraw your consent, the page deletes the Google Analytics cookies and no longer loads it. Closing the banner with the × is the same as declining, and scrolling the page does not count as consent. We remember your choice in the browser for six months: after that, or if you clear your browser data, the banner appears again.</p>
{/se-google}<p>{senza-google}The only data collected automatically{/senza-google}{se-google}Without your permission, the only data collected automatically{/se-google} is in the technical logs of the service that hosts the website, GitHub Pages: GitHub records the IP address of visitors to protect the service from abuse, and processes it as an independent controller, under its own privacy statement. It is not a cookie and it is not used to follow you from one website to another.</p>
{se-turnstile}<p>Only when you start writing in a form does the page load Turnstile, the Cloudflare check that tells people apart from automated programs sending spam. Turnstile does not use cookies, but it stores in the browser a piece of technical data that it needs only for this check, not to track you or for advertising. It is a technical tool, necessary for the security of the form you are using: for this reason, as with technical cookies, no consent is needed (art. 122 of the Italian Personal Data Protection Code).</p>
{/se-turnstile}<p>When you send a form, the data goes directly to the Google service the Foundation uses to receive it, as the <a class="link" href="{→en/privacy-policy}">privacy policy</a> explains. When you donate by card or with PayPal, the payment takes place on Stripe’s pages and, if you choose PayPal, also on PayPal’s, which have their own rules on cookies: you will find them in their privacy notices, before you pay.</p>
<p>{senza-google}If one day we add tools that require consent, this page will change and the banner will appear. {/senza-google}For everything else, read the <a class="link" href="{→en/privacy-policy}">privacy policy</a>.</p>
""")

# il titolo della scheda (e di Google) e la riga sotto il titolo, al massimo 155 caratteri
TITOLI_EN = {
    "en": "Fondazione La Rosa d’Oro — an Italian charity in Milan",
    "en/about-us": "About us: the Foundation, its values and its story",
    "en/support-a-project": "Support a project: La Via delle Erbe, Lux, The Rainbow Bridge",
    "en/partners": "Partners: who we work with",
    "en/donate": "Donate by card, PayPal or bank transfer",
    "en/privacy-policy": "Privacy policy: how we handle your data",
    "en/cookie-policy": "Cookie policy: what the website stores in your browser",
}
DESCRIZIONI_EN = {
    "en": "An Italian charity in Milan: tending the land, caring for people and walking beside them at the end of life. Who we are, our projects, how to donate.",
    "en/about-us": "Born from a meeting in Assisi and established in Milan in 2026, the Foundation brings together farming, medicine and care. Our values, story, founders.",
    "en/support-a-project": "The Foundation’s projects raising funds: the medicinal plants of La Via delle Erbe, Lux for the digital world, The Rainbow Bridge at the end of life.",
    "en/partners": "Who Fondazione La Rosa d’Oro works with: Orizzonti Celesti in Switzerland, Libellule nel cuore, notary Fabio Franco, Quietude®.",
    "en/donate": "Give to Fondazione La Rosa d’Oro by card, PayPal or bank transfer, once or every month. Tax relief in Italy, and giving from Switzerland.",
    "en/privacy-policy": "How Fondazione La Rosa d’Oro handles your data, in plain words: what we collect, why, for how long, who processes it and what your rights are.",
    "en/cookie-policy": "Which cookies the website of Fondazione La Rosa d’Oro uses, Google Analytics only with your consent, and how to change your mind.",
}
