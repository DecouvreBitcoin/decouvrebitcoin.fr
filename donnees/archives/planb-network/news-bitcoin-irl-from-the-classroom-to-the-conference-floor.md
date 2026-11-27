# Plan ₿ Network

- URL : https://planb.network/news/article/bitcoin-irl-from-the-classroom-to-the-conference-floor-73dee9de-917a-11f0-b67c-379c8aa3722b
- Source : live
- Date de récupération : 2026-11-27
- Statut HTTP : 200

## Texte visible (nettoyé)

Bitcoin IRL: From the Classroom to the Conference Floor
Plan ₿ Studio
•
2 Sept 2025
Introduction
This summer, Plan ₿ Studio took Bitcoin off the screen and into real life. First, we set up a living lab at PoW.Space during the Plan ₿ Summer School in Lugano. Weeks later, we scaled those same experiments to one of Bitcoin’s most iconic gatherings — the Baltic Honeybadger conference in Riga. Two settings, two very different audiences, one goal: to show that Bitcoin is not only money, but also a medium for play, creativity, and community.
Lugano – Bitcoin IRL
Plan ₿ Studio was invited by PoW.space in the heart of Lugano Switzerland to design an accessible layer of interactivity for the ongoing Summer school.
As a design studio, our approach sits at the intersection of Bitcoin infrastructure and creative design. Open source, experimental, built to be hacked and tested through education and entertainment. As always, we approach Bitcoin not only through infrastructure but also through creativity, prototyping interactive artworks and playful installations that make abstract technologies tangible.
Our role was to engage students to interact with prototypes that turned Lightning payments into physical reactions, in playful, hands-on experiments, allowing them to stress test the applications deployed in the hub. The goal was to run a live crash test of different Bitcoin-powered applications that could later be scaled into real-world scenarios for the hub and its visitors and regular users.
Those experiments with Bitcoin interactivity, show that technology becomes much more engaging when it leaves the screen and enters the real world. With few sats, they were able to play with their surroundings in the hub activating interactive artworks, lights, pill candy machines dispensers, a smoke machine and a treasure hunt adapted to the venue.
Play, Hack, Improve, Repeat.
Technically speaking, we deployed a BTC Pay Server instance connected to a Blink node and wallet. Initial tests showed stable performance under light network usage, but latency increased drastically under load, reaching up to 10 minutes. The root cause was identified as the Blink node’s response times, not Wi-Fi congestion.
To maintain reliability, we migrated operations to LNbits for the Summer School while continuing BTC Pay Server infrastructure development for the Riga event. Strike was evaluated as an alternative but ruled out due to custodial requirements and registration constraints.
The final architecture used an Ark wallet connected to an Arkade Lightning (Boltz) node, which eliminated latency issues and enabled smooth operation during Baltic Honeybadger.
Key contributions came from Kukks, the BTC Pay Server team, and the ARK team. Their support allowed us to implement GPIO activation and adapt BTC Pay Server beyond its standard use cases.
Real-world testing in Lugano validated this modified setup, highlighted optimization opportunities, and confirmed the robustness of the solution. Ongoing support from Kukks and critical involvement from ARK were instrumental in achieving production readiness.
Treasure Hunt: A Cornerstone of Our Portfolio
For this edition, we developed an adaptive treasure hunt that evolved daily with the students’ lectures, delivered by invited speakers such as Preston Pysh and Efrat Fenigson.
Each day, the Hunt reset at midday with a new question based on the previous lecture. To advance in their quest, students validated their answers with our team and gradually collected twelve keywords along the week that together formed the final passphrase to unlock the chest.
Beyond simple quizzes, the Hunt integrated decoding challenges playing with Caesar ciphers, ROT13/21, SHA-256 hashes, and other encoding methods. This approach combined knowledge checks and practical interactiveness. The result was a flexible framework that adapted seamlessly to the academic program, turning lectures into an evolving game and making Bitcoin concepts more engaging, fun and memorable.
Why It Matters
Ultimately, these interventions demonstrate that Bitcoin is not only money but also medium.
By turning Bitcoin payments into tangible interactivity, we make bitcoin easy to try, fun to use and hard to ignore.
We believe that this kind of hands-on interaction accelerates adoption. When people see Bitcoin as a tool they can touch, test, repurpose and enjoy. Making Bitcoin fun is not trivial; it’s essential to expand the network while turning spectators into participants.
Bitcoin is not only money, but a medium for culture, art, and experimentation showing the potential of a protocol that can light a lamp as easily as it can move value across the globe in seconds. Making Bitcoin tangible and playful is not just a design choice : it is a strategy to accelerate understanding, adoption, and innovation across a wider spectrum of society.
Lugano gave us the chance to test prototypes with students in a controlled environment — pushing Bitcoin to its limits, breaking things, and fixing them on the fly. But we knew the real test was still ahead. Could these ideas survive in the wild, under the pressure of hundreds of Bitcoiners? Lugano was our lab. Riga would be the wild. With our prototypes tested and refined, it was time to see if they could survive the pressure of hundreds of Bitcoiners
Riga – Baltic Honeybadger Conference
After the classroom came the conference floor. From the quiet hub of Lugano, we moved into the chaos of Baltic Honeybadger — one of the most significant gatherings for Bitcoin developers, enthusiasts, and builders, held in Riga on 9–10 August 2025.
For this edition, our Cypherpillar took over the Chill Zone and introduced the public to our tutorials on the Workshop stage. Printed on the crew’s T-shirts, it acted as a quiet companion and a shared identity, representing the hacking spirit we bring to every project.
Conferences are a playground for continuous building and stress testing: adapting setups in real time, experimenting with interactive installations, and troubleshooting on the fly to ensure a seamless experience for attendees. Our intervention aimed to create an environment where participants could relax, connect, and discover Bitcoin and Lightning in playful and impactful ways. The Chill Zone became a place to recharge, spark conversations, and even play collaborative games while learning about Plan ₿ Network’s mission.
The Baltic Honeybadger team also gave us the opportunity to curate and organize the official afterparty, reminding us that creativity thrives not only in structured environments like workshops and talks, but also in moments of celebration, where ideas and people collide.
Another event, another Treasure Hunt
A highlight of Plan ₿ Studio’s intervention was the interactive treasure hunt, a gamified journey designed to keep participants engaged throughout the conference.
Starting from a designated point, participants followed clues by scanning hidden QR codes scattered across the conference venue.
Each correct answer led to the next clue, guiding them step by step through an immersive adventure.
Along the way, participants collected 12 secret words that, once assembled, revealed a unique recovery seed phrase.
To complete the hunt, participants returned to the starting point, entered their phrase into a secure chest, and unlocked the final prize.
The hunt was met with enthusiastic participation, stretching even beyond the conference venue into outdoor spaces. In the end, two winners successfully completed the challenge and celebrated their victory!
Workshop Stage : IoT Powered by Lightning
Beyond playful activities, Plan ₿ Studio also hosted a workshop series focused on the Internet of Things (IoT) and its applications within the Lightning Network.
We began with an introduction to the origins and foundations of IoT. The session then transitioned into practical demonstrations of how IoT devices can interact with Bitcoin’s Lightning layer. As a centerpiece, we showcased the smoke machine hack, breaking down each step of the project: from the hardware setup to the software programming that powered it. Through live explanations, participants were given a clear view of how creativity, hardware, and Lightning integration can converge.
This workshop allowed attendees to understand IoT not just conceptually but in a highly practical, entertaining way.
Building the official Baltic Honeybadger After Party
To close the conference, Plan ₿ Studio organized the official after party, a celebration that combined art, music with local live DJs and Satoshi Rockamoto along with Bitcoin-powered interactivity. The event took place in Teritorija, an old abandoned factory that was super powered with fun Lightning-powered applications.
Plan ₿ Studio created an interactive scenography showcasing a giant Honeybadger head that emitted smoke each time a participant scanned a QR code and sent a Lightning payment.
The famous smoke machine made another appearance, integrated into the party space. The event included live performances during the already mentioned Rockamoto, Rolling Dynamite, Mark Kadek and more animated the night along with a fire show, and installations designed to immerse attendees in the creative spirit of Bitcoin culture. Naturally, the entire bar offered bitcoin drinks and ran on Ark powered payments.
Wrap-up
Throughout our different interventions, Plan ₿ Studio hacked some interactivity into Baltic Honeybadger 2025. Not only talking and teaching about Bitcoin, we built ways for people to play with it, play with Lightning, and trigger devices in real life.
By mixing art, code, and community, we created spaces where Bitcoiners could tinker, connect, and imagine what’s next in the ecosystem.
From classrooms to conferences, the journey showed us how Bitcoin can scale from small prototypes to global showcases. For Plan ₿ Studio, Bitcoin IRL is not a gimmick, but a strategy: a way to accelerate adoption, spark curiosity, and inspire builders everywhere.
Author: Written by Plan B Studio
Continue reading...

Plan ₿ Studio: Case Study

Jul 2025

Plan ₿ Network at BTC Prague 2025

May 2025

From Taipei to the World: A Bitcoin Story on How Plan ₿ Network and Adam Back Spent a Full Week Orange-Pilling Taipei

Dec 2024

Pack4communities Are Here!

Nov 2024

Plan ₿ Network and Cercle du Coin support French meet-ups!

Oct 2024

Exploring Taiwan’s Bitcoin Future: Our Global Expansion Director and Oleg’s Journey with Plan ₿ Network

Oct 2024

Plan ₿ in Taiwan: Giacomo and our Global Expansion Director on Bitcoin Education

May 2024

Supporting El Salvador's Bitcoin Adoption from a Bottom-Up Approach !

Feb 2024

Supporting Africa's Bitcoin Adoption from a Bottom-Up Approach!

Feb 2024

## Liens sortants

- https://planb.network/
- https://planb.network/academy — Academy
- https://planb.network/hubs — Hubs
- https://planb.network/funds — Funds
- https://planb.network/news — News
- https://planb.network/about — About
- https://planb.academy/ — Start learning
- https://planb.network/news/article/plan-studio-case-study-ab346777-7a81-41b7-a456-c0607fe5fbd1 — Plan ₿ Studio: Case Study Jul 2025
- https://planb.network/news/article/plan-network-at-btc-prague-2025-3f7c6a56-0337-4c38-9833-3615990c3786 — Plan ₿ Network at BTC Prague 2025 May 2025
- https://planb.network/news/article/from-taipei-to-the-world-a-bitcoin-story-on-how-plan-network-and-adam-back-spent-a-full-week-orange-pilling-taipei-f4f3a721-55fe-4bd0-8f41-516c11d3ea90 — From Taipei to the World: A Bitcoin Story on How Plan ₿ Network and Adam Back Sp
- https://planb.network/news/article/pack4communities-are-here-2a520542-b32a-4140-86ed-61e12549c65b — Pack4communities Are Here! Nov 2024
- https://planb.network/news/article/plan-network-and-cercle-du-coin-support-french-meet-ups-666f027f-1ac1-4eeb-adbd-20760c405593 — Plan ₿ Network and Cercle du Coin support French meet-ups! Oct 2024
- https://planb.network/news/article/exploring-taiwans-bitcoin-future-our-global-expansion-director-and-olegs-journey-with-plan-network-812abfaf-9474-45d0-9440-4c2a10f19496 — Exploring Taiwan’s Bitcoin Future: Our Global Expansion Director and Oleg’s Jour
- https://planb.network/news/article/plan-in-taiwan-giacomo-and-our-global-expansion-director-on-bitcoin-education-18739418-fdd7-4a59-9696-5356f60de941 — Plan ₿ in Taiwan: Giacomo and our Global Expansion Director on Bitcoin Education
- https://planb.network/news/article/supporting-el-salvadors-bitcoin-adoption-from-a-bottom-up-approach-bcedac06-2c7f-498c-b4a5-7bb9977c4fba — Supporting El Salvador's Bitcoin Adoption from a Bottom-Up Approach ! Feb 2024
- https://planb.network/news/article/supporting-africas-bitcoin-adoption-from-a-bottom-up-approach-eaa70960-8e9b-4c64-8632-29ced08bb2d2 — Supporting Africa's Bitcoin Adoption from a Bottom-Up Approach! Feb 2024
- https://planb.network/legal — Legal
- https://twitter.com/planb_network
- https://www.youtube.com/@PlanBNetwork
- https://github.com/PlanB-Network
- https://www.linkedin.com/company/planb-network/
- https://discord.gg/8wuekdsHp5
- https://rumble.com/user/planb_network
- https://primal.net/planbnetwork

## Textes alternatifs des images

- Logo Plan ₿ Network
- Bitcoin IRL: From the Classroom to the Conference Floor
