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
    sotto="Beside life, from earth to heaven.",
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
<p><a class="vai" href="{→en/projects-to-support}">Our projects</a></p>
</div>
</div>
<p><a class="vai" href="{→en/projects-to-support}">Discover the Foundation’s projects, and how you can play your part</a></p>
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

# ------------------------------------------------------------ Projects to support (Progetti da sostenere)
TESTI_EN["en/projects-to-support"] = dict(
    sotto="Projects looking for funds, people and skills, to begin and to last.",
    corpo="""
<p>Here you will find the projects raising funds to come to life and to continue over time. For each one we say what it does, what it needs and how you can support it: with a donation, a memorial fund, a legacy or, for a business, with a share of sales or profits.</p>
<p>On this page:</p>
<ul class="stelle">
<li><strong><a class="link" href="#la-via-delle-erbe">La Via delle Erbe</a></strong> (The Way of Herbs): a social farm where medicinal plants from East and West are grown biodynamically;</li>
<li><strong><a class="link" href="#lux">Lux</a></strong>: for a more mindful and aware use of digital technology, social media and artificial intelligence, at every age;</li>
<li><strong><a class="link" href="#ponte-arcobaleno">Il Ponte Arcobaleno</a></strong> (The Rainbow Bridge): a team of a doctor, holistic therapists and volunteers who accompany people approaching the end of life in their own homes.</li>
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
<h3 class="progetto" id="ponte-arcobaleno">Il Ponte Arcobaleno: end-of-life accompaniment at home</h3>
{foto:PONTE ARCOBALENO|A double rainbow over the lake, between the mountains|cielo}
<p><strong>Who it is for.</strong> This project is designed to support and accompany people approaching the end of life who freely choose to live this passage in their own home.</p>
<p><strong>Aim.</strong> To provide the patient at home with a multidisciplinary team offering help at the end of life, with support for body, soul and spirit. The team is made up of a doctor, holistic therapists and trained volunteers, who are ready to go to the home of the person in the final stages of illness, from the preceding months or weeks up to the moment of passing. Under the project, the Foundation covers the cost of the professionals.</p>
<p><strong>What the support consists of.</strong> The group looks after the existential, emotional and religious needs of patients and their families as they face the final stage of life. These teams support anyone—believer or non-believer—in finding peace, meaning and a serene and dignified close to their life’s journey.</p>
<p>The spiritual care teams adapt their approach to each person’s own values, focusing on physical, emotional, social and spiritual suffering. The most common forms of support include:</p>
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
{se-stripe}<p><a class="invia" href="{stripe-progetto:ponte-arcobaleno}" target="_blank" rel="noopener">Support Il Ponte Arcobaleno</a></p>
<p class="nota">You choose the amount, and the donation goes to this project. For a bank transfer use the details on the <a class="link" href="{→en/donate}">Donate</a> page, with the reference “Ponte Arcobaleno”.</p>
{/se-stripe}{senza-stripe}<p>To support it, give by bank transfer, with the details on the <a class="link" href="{→en/donate}">Donate</a> page and the reference “Ponte Arcobaleno”.</p>
{/senza-stripe}<div class="invito">
<p>Would you like to help?</p>
<p>Il Ponte Arcobaleno is looking for more hands and more hearts to work with it. Are you a doctor, a nurse, a healthcare assistant or a therapist experienced in end-of-life care, or would you like to get involved as a volunteer? Tell us about yourself and <a class="link" href="mailto:segreteria@larosadoro.org">write to us</a>. If you feel you need the right tools before you start, email <a class="link" href="mailto:pontearcobaleno@larosadoro.org">pontearcobaleno@larosadoro.org</a> or see the <a class="link" href="{→eventi-e-formazione/formazione-accompagnamento}" hreflang="it">training page</a> (in Italian).</p>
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
{/se-mensile}<p class="nota">If you pay taxes in Italy, on the payment page you can add your codice fiscale (Italian tax code), optional, so that the donation already appears in your pre-filled tax return. Details in the <a class="link" href="{→privacy}#codice-fiscale" hreflang="it">privacy policy</a> (in Italian).</p>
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

# il titolo della scheda (e di Google) e la riga sotto il titolo, al massimo 155 caratteri
TITOLI_EN = {
    "en": "Fondazione La Rosa d’Oro — an Italian charity in Milan",
    "en/about-us": "About us: the Foundation, its values and its story",
    "en/projects-to-support": "Projects to support: La Via delle Erbe, Lux, Il Ponte Arcobaleno",
    "en/partners": "Partners: who we work with",
    "en/donate": "Donate by card, PayPal or bank transfer",
}
DESCRIZIONI_EN = {
    "en": "An Italian charity in Milan: tending the land, caring for people and walking beside them at the end of life. Who we are, our projects, how to donate.",
    "en/about-us": "Born from a meeting in Assisi and established in Milan in 2026, the Foundation brings together farming, medicine and care. Our values, story, founders.",
    "en/projects-to-support": "The Foundation’s projects raising funds: the medicinal plants of La Via delle Erbe, Lux for the digital world, Il Ponte Arcobaleno at the end of life.",
    "en/partners": "Who Fondazione La Rosa d’Oro works with: Orizzonti Celesti in Switzerland, Libellule nel cuore, notary Fabio Franco, Quietude®.",
    "en/donate": "Give to Fondazione La Rosa d’Oro by card, PayPal or bank transfer, once or every month. Tax relief in Italy, and giving from Switzerland.",
}
