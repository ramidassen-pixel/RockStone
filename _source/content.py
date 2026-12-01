# Shared content for the Rock Stone blog. Used by build.py for the artifact and the static site.
WA_NUMBER = "231770116115"          # 0770 116 115 in international format (Liberia +231)
PHONE_1 = "0770 116 115"
PHONE_2 = "0555 508 000"
AUTHOR = "Rami Dasin"
BRAND = "Rock Stone"
TAGLINE = "Construction & Building Materials"

def wa(text):
    from urllib.parse import quote
    return f"https://wa.me/{WA_NUMBER}?text={quote(text)}"

POSTS = [
 {
  "slug": "porcelain-vs-ceramic-tiles-liberia",
  "title": "Porcelain vs Ceramic Tiles: Which Is Best for Your Home in Liberia?",
  "short": "Porcelain vs ceramic",
  "meta": "Porcelain or ceramic tiles? A plain guide for Liberian homes: water absorption, rainy season, verandahs, bathrooms, cost and which tile glue to use. From Rock Stone.",
  "keywords": "porcelain vs ceramic tiles, tiles in Liberia, floor tiles Monrovia, best tiles for rainy season, outdoor tiles Liberia",
  "category": "Buying guide",
  "read": "6 min read",
  "date": "2026-12-01",
  "img": "tile-showroom-porcelain-marble-look.jpg",
  "img_alt": "Tile showroom with large grey stone-look porcelain wall tiles and white marble-look slabs",
  "excerpt": "Both look good on the first day. The difference shows after two rainy seasons. Here is how to choose the right tile for each room, and why it matters in our climate.",
  "body": """
<p class="lede">Every week someone walks into Rock Stone holding a phone photo of a floor they love and asks one question: <em>porcelain or ceramic?</em> Both look good on the first day. The difference shows after two rainy seasons, a few dropped pots and a lot of mopping. This guide gives you the straight answer for every room in a Liberian home.</p>

<h2 id="difference">The real difference in one minute</h2>
<p>Porcelain and ceramic are both made from clay and fired in a kiln. Porcelain uses finer, denser clay and is fired hotter. That makes it harder and almost waterproof. Ceramic is lighter, softer and easier to cut, and it usually costs less.</p>

<div class="table-wrap"><table>
<thead><tr><th scope="col">What matters</th><th scope="col">Porcelain</th><th scope="col">Ceramic</th></tr></thead>
<tbody>
<tr><th scope="row">Water absorption</th><td>0.5% or less (ISO 13006 group BIa)</td><td>Usually above 3%</td></tr>
<tr><th scope="row">Strength</th><td>Very hard, resists chipping</td><td>Good for walls and light traffic</td></tr>
<tr><th scope="row">Outdoor and verandah</th><td>Yes, choose a matt or anti-slip finish</td><td>Not recommended</td></tr>
<tr><th scope="row">Bathroom floor</th><td>Best choice</td><td>Fine on walls, weaker on floors</td></tr>
<tr><th scope="row">Cutting and fixing</th><td>Needs a good cutter and improved (C2) tile glue</td><td>Easier, standard (C1) glue works</td></tr>
<tr><th scope="row">Price</th><td>Higher per m²</td><td>Lower per m²</td></tr>
</tbody></table></div>

<h2 id="climate">Why our climate changes the answer</h2>
<p>Liberia gets some of the heaviest rain in West Africa, and the rainy season runs for about half the year. Humidity stays high even in the dry months. Water is the enemy of a tiled floor. It soaks into weak tiles, loosens the glue under them and leaves dark stains in the grout.</p>
<p>That is why we tell most customers to use <strong>porcelain anywhere water reaches the floor</strong>: verandahs, outside steps, bathrooms, kitchens and the area by the front door where everyone comes in with wet shoes.</p>

<h2 id="room-by-room">Room by room: what we recommend</h2>
<ul class="checks">
<li><strong>Sitting room and bedrooms:</strong> Either works. Porcelain 60×60 cm or 60×120 cm gives a clean, modern look with fewer grout lines. Ceramic is the budget option.</li>
<li><strong>Bathroom floor:</strong> Matt or anti-slip porcelain. Look for a slip rating of R10 or higher. Polished tile and wet feet do not mix.</li>
<li><strong>Bathroom and kitchen walls:</strong> Ceramic is perfect here. It is light, easy to cut around pipes and comes in many decorative designs.</li>
<li><strong>Verandah, porch and outside steps:</strong> Porcelain only, with a textured or matt surface.</li>
<li><strong>Shops, offices and churches:</strong> Porcelain. Heavy foot traffic wears ceramic glaze much faster.</li>
</ul>

<h2 id="glue">Do not forget the glue</h2>
<p>The most common mistake we see is a good tile fixed with the wrong adhesive. Porcelain absorbs almost no water, so plain cement and sand does not grip it well. The tiles sound hollow when you knock on them and they start lifting within a year.</p>
<p>Use a proper cement-based tile adhesive. For large porcelain (60×60 cm and bigger) ask for an improved C2 adhesive. Ceramic wall tiles are fine with a standard C1 adhesive. Our team will tell you which bag matches the tile you pick.</p>

<div class="callout">
<p class="callout-title">Quick rule</p>
<p>If the floor will ever be wet, choose porcelain. If it is a wall or a dry room and you want to save money, ceramic is a smart choice.</p>
</div>

<h2 id="next">Not sure how many boxes you need?</h2>
<p>Use our free <a href="#tile-calculator" data-view="tile-calculator">tile, glue and grout calculator</a>. Enter your room size and it works out the boxes, adhesive bags and grout, then sends the list straight to our WhatsApp for a price.</p>
""",
  "faq": [
   ("Is porcelain tile better than ceramic?", "For floors, bathrooms and outdoor areas, yes. Porcelain absorbs 0.5% water or less, so it handles Liberia's long rainy season better. Ceramic is cheaper and works well on walls and in dry rooms."),
   ("Can I use ceramic tiles outside?", "We do not recommend it. Ceramic absorbs more water and the glaze can crack or become slippery. Use matt or anti-slip porcelain for verandahs and steps."),
   ("What glue should I use for porcelain tiles?", "Use a cement-based tile adhesive, not plain cement and sand. For large porcelain tiles such as 60×60 cm, use an improved C2 adhesive."),
  ],
 },
 {
  "slug": "tile-calculator",
  "title": "How Many Tiles Do I Need? Free Tile, Glue and Grout Calculator",
  "short": "Tile calculator",
  "meta": "Work out how many tiles, boxes, bags of tile glue and grout you need for any room. Free calculator, then send the list to Rock Stone on WhatsApp for a price.",
  "keywords": "how many tiles do I need, tile calculator, tile glue calculator, tiles per square metre, floor tile boxes",
  "category": "Free tool",
  "read": "2 min",
  "date": "2026-12-01",
  "img": "rock-stone-showroom-liberia.jpg",
  "img_alt": "Rock Stone building materials store front with logo on the shutters",
  "excerpt": "Enter your room size and tile size. Get the number of boxes, glue bags, grout and leveling clips, then send the list to us on WhatsApp in one tap.",
  "body": "__CALCULATOR__",
  "faq": [
   ("How many extra tiles should I buy?", "Add 10% for a straight layout and 15% for a diagonal or herringbone layout. Extra tiles cover cuts, breakage and future repairs, and the same batch may not be in stock later."),
   ("How much tile glue do I need per square metre?", "For floor tiles around 60×60 cm, plan on roughly 4 to 5 kg per m², so one 20 kg bag covers about 4 m². Uneven floors and bigger tiles need more."),
   ("How many tiles are in a box?", "It depends on the size and the factory. Many 60×60 cm boxes hold 4 pieces (1.44 m²). Always check the label on the box, or ask us on WhatsApp."),
  ],
 },
 {
  "slug": "bathroom-tile-ideas",
  "title": "7 Bathroom Tile Ideas for Liberian Homes (and the Face Basin to Match)",
  "short": "Bathroom tile ideas",
  "meta": "Seven bathroom tile ideas that work in Liberia's humid climate: feature walls, marble look, matt floors, wall-hung basins and more. Plan your bathroom with Rock Stone.",
  "keywords": "bathroom tile ideas, bathroom tiles Liberia, face basin Monrovia, marble look tiles, small bathroom design",
  "category": "Design ideas",
  "read": "5 min read",
  "date": "2026-12-01",
  "img": "bathroom-tile-idea-geometric-marble.jpg",
  "img_alt": "Modern bathroom with a geometric marble pattern feature wall, round mirror, wooden vanity and white face basin",
  "excerpt": "A bathroom is the room guests judge your house by. These seven ideas look expensive, stay easy to clean and stand up to humidity.",
  "body": """
<p class="lede">The bathroom is small, but it is the room visitors remember. It is also the room that suffers most from water and humidity. The good news is that the right tiles make a small bathroom look expensive without a big budget. Here are seven ideas our customers love.</p>

<h2 id="feature-wall">1. One bold feature wall</h2>
<p>Pick one wall, usually behind the face basin or the shower, and give it a patterned or geometric tile. Keep the other three walls plain. You get the wow effect while spending on only a few square metres of decorative tile.</p>

<h2 id="marble-look">2. Marble look without the marble price</h2>
<p>Marble-look porcelain gives the white stone with grey veins that people associate with hotels. It does not stain like real marble, it needs no sealing and it costs far less. Large 60×120 cm slabs on the wall look the most luxurious.</p>

<h2 id="matt-floor">3. Matt or anti-slip floor tiles</h2>
<p>A shiny floor looks great in the showroom and dangerous with wet feet. Choose a matt or textured porcelain with a slip rating of R10 or higher for the bathroom floor. Grey stone looks hide water marks between cleanings.</p>

<h2 id="big-tiles">4. Bigger tiles, fewer grout lines</h2>
<p>Grout lines collect dirt and mould in humid weather. Bigger tiles mean fewer lines to scrub. Even in a small bathroom, 60×60 cm on the floor makes the room feel wider.</p>

<h2 id="dark-grout">5. Choose grout colour on purpose</h2>
<p>White grout on a bathroom floor turns grey within months. Match the grout to the tile, or go one shade darker. On a white wall, a light grey grout stays clean much longer than pure white.</p>

<h2 id="basin">6. Let the face basin be the centrepiece</h2>
<p>A countertop basin on a simple wooden or stone shelf instantly makes a bathroom look modern. Pair it with a wall-mounted tap and a round mirror. Ask us to show you face basins that match the tile you choose, so the whites and greys work together.</p>

<h2 id="wet-zone">7. Protect the wet zone properly</h2>
<p>Behind the beautiful tiles, the shower area needs a waterproofing layer and a good adhesive. Skipping this is the number one reason bathroom tiles crack and leak into the next room. Ask your mason about waterproofing before the first tile goes on.</p>

<div class="callout">
<p class="callout-title">Planning a bathroom?</p>
<p>Send us the size of your bathroom and a photo on WhatsApp. We will suggest floor tile, wall tile, glue and a matching face basin in one list.</p>
</div>
""",
  "faq": [
   ("What is the best floor tile for a bathroom?", "Matt or anti-slip porcelain with a slip rating of R10 or higher. It absorbs almost no water and is safe with wet feet."),
   ("What size tile is best for a small bathroom?", "60×60 cm on the floor works well even in small rooms. Fewer grout lines make the room look bigger and easier to clean."),
   ("Do you sell face basins?", "Yes. Rock Stone stocks face basins and other bathroom items alongside tiles. Message us on WhatsApp to see what is available now."),
  ],
 },
]

PARTNER = {
 "slug": "partners",
 "title": "Rock Stone Partner Program for Masons, Tilers and Contractors",
 "meta": "Masons, tilers, contractors and designers: refer clients to Rock Stone and earn rewards. Join on WhatsApp.",
}
