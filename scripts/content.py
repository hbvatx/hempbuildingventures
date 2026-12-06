"""Resource center content. Each article has a short 'answer' (shown first, for
answer engines and AI search), sections, and optional FAQs (emitted as FAQPage
structured data). Edit text here, then run: python3 scripts/build-pages.py"""

UPDATED = "2026-12-06"

ARTICLES = [
    {
        "slug": "what-is-hempcrete",
        "title": "What Is Hempcrete? A Plain-English Guide",
        "description": "Hempcrete is a bio-based building material made from hemp hurd, a lime binder, and water. Learn how it's made, how it's used in walls, and its pros and cons.",
        "kicker": "Hempcrete basics",
        "answer": "Hempcrete (also called hemp-lime) is a lightweight, insulating building material made by mixing hemp hurd, the chopped woody core of the hemp stalk, with a lime-based binder and water. It is cast or placed around a structural frame to form walls that insulate, regulate humidity, resist fire and mold, and store carbon. Hempcrete is not load-bearing; the frame carries the structure.",
        "sections": [
            ("What hempcrete is made of", [
                "Hempcrete has three ingredients:",
                ["<strong>Hemp hurd (shiv):</strong> the woody inner core of the industrial hemp stalk, chopped into small pieces. It is porous and full of air, which is where hempcrete gets its insulating value.",
                 "<strong>Lime binder:</strong> usually hydrated lime, sometimes blended with small amounts of hydraulic lime or pozzolans to help it set. The lime coats the hurd and hardens around it.",
                 "<strong>Water:</strong> activates the binder so the mix can set and cure."],
                "The result is closer to a rigid insulation than to concrete. Despite the name, hempcrete contains no cement aggregate and is far lighter than concrete.",
            ]),
            ("How hempcrete is used in a building", [
                "Hempcrete is most often used as wall infill around a timber or light-gauge frame. Builders set up temporary forms, place and lightly tamp the mix, then move the forms up the wall. It can also be used as pre-cast hemp blocks, as roof and floor insulation, and as an insulating render on existing walls.",
                "Once the walls dry, they are finished with breathable lime or clay plasters inside and out. Breathable finishes matter: they let moisture move through the wall instead of trapping it.",
            ]),
            ("Benefits of hempcrete", [
                ["<strong>Stores carbon.</strong> Hemp absorbs CO&#8322; as it grows, and lime re-absorbs CO&#8322; as it cures, so hempcrete walls can store more carbon than was emitted making them.",
                 "<strong>Insulation plus thermal mass.</strong> Hempcrete insulates and also stores heat, which smooths out indoor temperature swings.",
                 "<strong>Humidity buffering.</strong> The wall absorbs and releases moisture vapor, helping keep indoor humidity in a comfortable range.",
                 "<strong>Fire resistance.</strong> The lime binder makes hempcrete highly resistant to fire.",
                 "<strong>Mold and pest resistance.</strong> Lime is strongly alkaline, which discourages mold, and the wall offers no food for termites or rodents.",
                 "<strong>Non-toxic.</strong> No foams, fiberglass, or high-VOC products in the wall assembly."],
            ]),
            ("Limitations to know about", [
                ["<strong>Not structural.</strong> Hempcrete needs a frame to carry roof and floor loads.",
                 "<strong>Drying time.</strong> Cast-in-place walls need weeks to months to dry before final plaster, depending on climate and season.",
                 "<strong>Thicker walls.</strong> Walls are commonly around 10 to 12 inches thick to reach good insulating performance, which affects floor plans and window details.",
                 "<strong>Specialized labor.</strong> Fewer crews have hemp experience, so finding trained installers matters.",
                 "<strong>Code familiarity.</strong> Hemp-lime is newer to U.S. codes, so some building departments will need more information. See our <a href=\"/resources/hempcrete-building-codes/\">guide to building codes</a>."],
            ]),
        ],
        "faqs": [
            ("Is hempcrete the same as concrete?", "No. Hempcrete uses a lime binder and hemp hurd instead of cement and stone aggregate. It is much lighter, insulates far better, and is not used as a structural material."),
            ("Is hempcrete load-bearing?", "No. Hempcrete is used as infill and insulation around a structural frame, usually wood. The frame carries the building's loads."),
            ("How long does hempcrete last?", "Lime-based walls continue to harden over time, and well-detailed hempcrete walls protected from standing water can last for many decades."),
        ],
    },
    {
        "slug": "hempcrete-vs-conventional-construction",
        "title": "Hempcrete vs. Conventional Wall Construction",
        "description": "How hempcrete walls compare with standard wood-frame walls insulated with fiberglass or foam: insulation, moisture, fire, health, carbon, cost, and build time.",
        "kicker": "Comparisons",
        "answer": "Compared with a typical wood-frame wall insulated with fiberglass or foam, a hempcrete wall is thicker and slower to build, but it combines insulation, thermal mass, humidity control, fire resistance, and pest resistance in one material, avoids synthetic insulation, and stores carbon instead of emitting it. Upfront cost is often higher today because materials and experienced crews are less common.",
        "sections": [
            ("Side-by-side comparison", [
                {"table": [
                    ["", "Hempcrete wall", "Conventional framed wall"],
                    ["Insulation", "Insulation and thermal mass in one solid layer", "Cavity insulation between studs; studs create thermal bridges"],
                    ["Moisture", "Vapor-open; absorbs and releases humidity", "Relies on membranes and vapor control layers"],
                    ["Fire", "Highly fire resistant lime-based material", "Depends on drywall and insulation type; foams are combustible"],
                    ["Pests & mold", "Alkaline lime resists mold; nothing for pests to eat", "Cavities and organic facings can host mold or pests if wet"],
                    ["Indoor air", "No foams or fiberglass; non-toxic finishes", "Varies with products; some emit VOCs"],
                    ["Carbon", "Stores carbon in the wall", "Foam and cement products carry significant embodied carbon"],
                    ["Build time", "Slower: placement plus drying time", "Fast, familiar process"],
                    ["Upfront cost", "Often higher today", "Usually lower"],
                ]},
            ]),
            ("Where hempcrete makes the most sense", [
                ["Homeowners who prioritize healthy indoor air and non-toxic materials.",
                 "Projects with carbon or sustainability goals.",
                 "Climates with large daily temperature swings, where thermal mass helps.",
                 "Owners planning to stay long-term, where comfort and durability pay off over time.",
                 "Retrofits of older masonry buildings that need breathable insulation."],
            ]),
            ("Where conventional construction may fit better", [
                ["Very tight budgets or schedules where speed matters most.",
                 "Sites where no experienced hemp crew is available and training isn't an option.",
                 "Projects where wall thickness can't be accommodated."],
                "A good middle path is a hybrid: hempcrete for exterior walls, conventional methods elsewhere. We can help you weigh the trade-offs for your project.",
            ]),
        ],
        "faqs": [
            ("Is hempcrete more expensive than a normal wall?", "Upfront, it often is, mainly because materials and experienced labor are less widely available. Costs vary a lot by region and project, and long-term comfort, durability, and energy savings are part of the value."),
            ("Does a hempcrete house need a vapor barrier?", "Hempcrete walls are designed to be vapor-open, so they are normally finished with breathable lime or clay plasters rather than sealed with plastic vapor barriers. Your designer should detail the full wall assembly for your climate."),
        ],
    },
    {
        "slug": "hempcrete-building-codes",
        "title": "Is Hempcrete Allowed by Building Codes?",
        "description": "Hemp-lime (hempcrete) construction is recognized in the International Residential Code. Learn what that means, how local adoption works, and how to prepare for permits.",
        "kicker": "Codes & permits",
        "answer": "Yes. Hemp-lime (hempcrete) construction is addressed in the 2024 International Residential Code (IRC) in Appendix BL. Appendices apply only where a city, county, or state adopts them, so whether you can permit hempcrete under that appendix depends on your local jurisdiction. Where it isn't adopted, building officials can still approve hempcrete as an alternative material with supporting documentation.",
        "sections": [
            ("What the IRC appendix means", [
                "The International Residential Code is the model code most U.S. jurisdictions use for one- and two-family homes. Including hemp-lime construction gives building officials a recognized reference for how hempcrete walls should be built, which makes permitting more straightforward.",
                "Because it is an appendix, it is optional: each jurisdiction decides whether to adopt it, and when it moves to the 2024 edition of the code at all.",
                "The appendix treats hempcrete as non-structural infill around wall framing. It also notes that hemp-lime walls do not carry a formal fire-resistance rating unless they are built as a tested, listed assembly, so where a rated wall is required, your designer will need a listed assembly or another approved approach.",
            ]),
            ("If your jurisdiction hasn't adopted it", [
                "Most codes include a path for alternative materials and methods. Building officials can approve a material that isn't specifically listed if it is shown to meet the intent of the code. Helpful documentation includes engineering for the structural frame, product data for the binder and hemp, published test results, and drawings showing the full wall assembly.",
            ]),
            ("How to prepare for a hemp building permit", [
                {"steps": [
                    ("Call your building department early", "Ask which edition of the IRC is in effect, whether Appendix BL has been adopted, and what they'll want to see."),
                    ("Work with an experienced designer", "Drawings should show the frame, wall thickness, foundation details, moisture protection, and plaster finishes."),
                    ("Gather product documentation", "Binder and hemp hurd data sheets and any available test reports."),
                    ("Plan inspections", "Agree on inspection points for the frame before infill, and for the finished wall."),
                ]},
            ]),
            ("Is industrial hemp legal to build with?", [
                "Yes. The 2018 Farm Bill removed industrial hemp from the federal list of controlled substances. Hemp building materials come from the stalk, contain no meaningful THC, and are legal to buy, ship, and build with.",
            ]),
        ],
        "faqs": [
            ("Which building code covers hempcrete?", "The 2024 International Residential Code includes Appendix BL, Hemp-Lime (Hempcrete) Construction. It applies where a jurisdiction adopts it."),
            ("Can I get a permit for a hempcrete house?", "In many places, yes. Start by asking your local building department whether they have adopted the hemp-lime appendix, or whether they will review hempcrete as an alternative material."),
            ("Is it legal to build with hemp?", "Yes. Industrial hemp has been federally legal since the 2018 Farm Bill, and hemp building materials contain no meaningful THC."),
        ],
    },
    {
        "slug": "planning-a-hemp-home",
        "title": "Planning a Hemp Home: Step by Step",
        "description": "A practical roadmap for building a hempcrete home or addition, from feasibility and design to construction, drying, and finishing.",
        "kicker": "Planning",
        "answer": "Planning a hemp home follows the same path as any custom build, with a few hemp-specific steps: confirm feasibility and code approval early, design walls and details for hemp-lime, schedule construction around drying time, and finish with breathable plasters. Bringing in hemp-experienced help at the design stage saves time and money later.",
        "sections": [
            ("The roadmap", [
                {"steps": [
                    ("Define goals and budget", "Decide what matters most: health, carbon, comfort, cost, or schedule. This shapes every later choice."),
                    ("Check feasibility", "Review site, climate, and local code adoption. Talk to your building department about hemp-lime."),
                    ("Design for hemp", "Plan for thicker walls, deep window reveals, a raised base to keep hempcrete away from ground moisture, and generous roof overhangs."),
                    ("Engineer the frame", "The structural frame carries the loads; hempcrete is infill around it."),
                    ("Source materials", "Line up hemp hurd and binder early so materials are on site when the crew is ready."),
                    ("Build in the right season", "Place hempcrete when temperatures are above freezing and walls will have good drying conditions."),
                    ("Let walls dry", "Allow weeks to months, depending on climate, before applying final plasters."),
                    ("Finish with breathable plasters", "Lime or clay plasters protect the walls while keeping them vapor-open."),
                ]},
            ]),
            ("Design details that matter", [
                ["<strong>Keep it dry at the base:</strong> raise hempcrete above grade on a stem wall or plinth and protect it from splash-back.",
                 "<strong>Overhangs:</strong> generous eaves protect plastered walls from rain.",
                 "<strong>Windows and doors:</strong> plan the frame and flashing for deep walls.",
                 "<strong>Services:</strong> plan electrical and plumbing runs before placement, since walls are solid once cast."],
            ]),
        ],
        "faqs": [
            ("How long does it take to build a hempcrete house?", "Framing and placement go at a pace similar to other custom work, but walls then need weeks to months of drying before final plaster, so plan extra time in the schedule."),
            ("Can you build with hempcrete in winter?", "Placement should happen above freezing and in conditions that let the walls dry. Many builders schedule hempcrete for spring through early fall."),
        ],
    },
    {
        "slug": "hemp-building-glossary",
        "title": "Hemp Building Glossary",
        "description": "Definitions of common hemp building terms: hempcrete, hemp hurd, shiv, lime binder, hemp blocks, thermal mass, vapor-open, and more.",
        "kicker": "Reference",
        "answer": "A quick reference to the terms you'll hear when planning a hemp building project, from hempcrete and hurd to lime binders, vapor-open walls, and embodied carbon.",
        "glossary": [
            ("Hempcrete", "A building material made of hemp hurd, a lime binder, and water, used as insulating wall, floor, and roof infill. Also called hemp-lime."),
            ("Hemp hurd", "The woody inner core of the hemp stalk, chopped into pieces for hempcrete. Also called shiv or shives."),
            ("Hemp fiber", "The long outer fibers of the hemp stalk, used in batt insulation, textiles, and composites."),
            ("Lime binder", "A binder based on hydrated lime, often blended with other lime types or pozzolans, that hardens around hemp hurd."),
            ("Carbonation", "The process by which lime re-absorbs CO2 from the air and hardens over time."),
            ("Hemp block", "A pre-cast, pre-dried block of hempcrete laid like masonry around a frame."),
            ("Cast-in-place", "Placing wet hempcrete into temporary forms on site around the structural frame."),
            ("Thermal mass", "A material's ability to store heat and release it slowly, smoothing out indoor temperature swings."),
            ("Vapor-open", "A wall that lets water vapor pass through it, so moisture can escape instead of being trapped."),
            ("Embodied carbon", "The greenhouse gas emissions from making, transporting, and installing building materials."),
            ("Carbon sequestration", "Capturing and storing carbon dioxide; in hempcrete, carbon stored by the plant and by curing lime."),
            ("Lime plaster", "A breathable finish made with lime, used inside and outside hempcrete walls."),
            ("Clay plaster", "A breathable interior finish made with clay, valued for humidity regulation."),
            ("IRC Appendix BL", "The appendix of the 2024 International Residential Code covering hemp-lime (hempcrete) construction."),
            ("Industrial hemp", "Cannabis sativa grown for fiber, grain, and hurd with very low THC; federally legal in the U.S. since the 2018 Farm Bill."),
        ],
        "sections": [],
        "faqs": [],
    },
]

# Site-wide FAQ (homepage + FAQ structured data)
SITE_FAQS = [
    ("What is hempcrete?", "Hempcrete is an insulating building material made from hemp hurd, a lime binder, and water. It is placed around a structural frame to form walls that insulate, regulate humidity, resist fire and mold, and store carbon."),
    ("Is hempcrete approved by building codes?", "Hemp-lime construction is covered in Appendix BL of the 2024 International Residential Code. It applies where a jurisdiction adopts it; elsewhere, officials can approve it as an alternative material."),
    ("Is hempcrete load-bearing?", "No. Hempcrete is infill and insulation; a timber or other structural frame carries the building's loads."),
    ("What services does Hemp Building Ventures offer?", "Consulting and feasibility, design support, hempcrete construction and installation, retrofits, materials sourcing, and training workshops."),
    ("Is building with hemp legal?", "Yes. Industrial hemp has been federally legal in the U.S. since the 2018 Farm Bill, and hemp building materials contain no meaningful THC."),
]
