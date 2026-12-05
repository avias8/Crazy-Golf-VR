#!/usr/bin/env python3
"""Writes courses/<slug>.html, one page per campaign course. Run from the repository root:
    python tools/build_course_pages.py
The pages are plain static HTML; edit COURSES below and re-run to change them."""
from html import escape
from pathlib import Path

STORE = "https://www.meta.com/en-gb/experiences/crazy-golf-vr/7242557155836637/?require_login=true"
SITE = "https://crazygolfvr.com"

# slug, media key, name, par, tagline, paragraphs, highlights (title, text), gallery [(file, alt)]
COURSES = [
    dict(slug="mistwood-meadows", key="field", name="Mistwood Meadows", par=18,
         tagline="A forest expedition along the river, and the first real race of the campaign.",
         clip="Mistwood Meadows: the fairway runs beside a river through the forest.",
         body=["Fresh out of the Introduction, Mistwood Meadows opens the campaign in a misty glen of meadows, creeks and tall trees. The route winds through three long fairways, and the river keeps getting in the way.",
               "Each creek is crossed by an oak drawbridge that stays up until somebody rings its bronze gong. Raptors hold the fairways and pterodactyls circle overhead, so keep the plunger gun handy."],
         points=[("Gong drawbridges", "Shoot the bronze gong with your plunger to lower each bridge across the creek."),
                 ("Raptors on the fairway", "They push back. Drive them off before they knock your ball around."),
                 ("Three long fairways", "Room to swing big and learn how the race clock works.")]),
    dict(slug="gongwatch-highlands", key="mountain", name="Gongwatch Highlands", par=30,
         tagline="Sunny boulder fields high above the lake, and a very large dinosaur on the fairway.",
         clip="Gongwatch Highlands: a giant stegosaurus stands beyond the trees on a sunny fairway, beside a wooden launch ramp.",
         body=["The second course climbs into the highlands: two islands of alpine fairway and boulder field, set above a wide lake.",
               "Launch pads fling you and your ball across the valley from one island to the next. Bumpers, high walls and a drawbridge shape the route, and shortcuts reward a brave line. Raptors roam the slopes, pterodactyls patrol the sky, and a giant stegosaurus stands right where you want to play."],
         points=[("Launch pads", "Ride a high arc across the valley between the two islands."),
                 ("Giant stegosaurus", "The biggest thing on any fairway in the campaign."),
                 ("Bumpers and shortcuts", "Bank shots and risky lines can save a lot of seconds.")]),
    dict(slug="sunscar-canyon", key="canyon", name="Sunscar Canyon", par=22,
         tagline="Red sandstone, a great stone arch and a race down to the oasis.",
         clip="Sunscar Canyon: flying under the great sandstone arch between the canyon walls.",
         body=["Sunscar Canyon winds between towering walls of red sandstone, under the great arch and past cliff dwellings cut into the rock, before it opens onto a desert oasis.",
               "The river has cut the canyon floor in several places. Each cut is crossed by a timber drawbridge that drops when you ring its gong. Route-map boards along the way show where the fairway goes next, and raptors and flyers make sure you do not get there quietly."],
         points=[("The great arch", "The fairway runs straight underneath it."),
                 ("River crossings", "Timber drawbridges, each lowered by a gong."),
                 ("Desert oasis", "Palms and water at the end of the red rock.")]),
    dict(slug="crystal-cavern", key="crystal", name="Crystal Cavern", par=26,
         tagline="Five halls deep underground, lit by giant crystals.",
         clip="Crystal Cavern: amber crystals on rock pillars beside a stone causeway that curves over a dark chasm.",
         body=["Crystal Cavern takes the race underground through five halls, each with its own colour: a blue arrival hall, a flooded teal hall, a violet gallery, an amber vault and a starlit grotto where the roof has fallen in and the night sky shows through.",
               "The fairway is a stone causeway over deep chasms, so a wild swing has a long way to fall. Rock walls with alternating archways hide the finish from the tee, gong drawbridges cross the water, and the crystals chime when the ball strikes them. Clear it solo and a cat joins you on the course."],
         points=[("Five crystal halls", "Blue, teal, violet, amber and starlit."),
                 ("Chasm causeway", "A narrow line over a very long drop. Your ball comes back to its last safe spot."),
                 ("Amber bank shot", "An optional crystal formation at the bend for a clever rebound.")]),
    dict(slug="cinderpeak-caldera", key="volcano", name="Cinderpeak Caldera", par=38, updated="Updated in 1.34",
         tagline="Climb an erupting volcano to the caldera at its summit.",
         clip="Cinderpeak Caldera: a smoke plume glows red above the summit while lava bursts from the slope below.",
         body=["Cinderpeak Caldera is the longest climb in the campaign: basalt causeways over rivers of lava, all the way up to the caldera at the summit.",
               "A smoke plume towers over the peak, lit from inside by lightning and the lava below, and fresh lava bursts from the slopes beside the fairway. Shoot the gongs with your plunger to drop the drawbridges, ride the launch pads and portals up the mountain, and watch for pterodactyls. A ball that lands in the lava comes back to its last safe spot."],
         points=[("Summit smoke and lightning", "New in update 1.34: a towering plume lit by lightning and lava."),
                 ("Lava bursts", "Fountains of lava erupt from the slopes and the lava lakes."),
                 ("Gongs, launch pads and portals", "Every way up the mountain needs a good shot first.")],
         gallery=[("volcano-scenic-5b", "Lava bursts from the slope below the glowing summit of Cinderpeak Caldera."),
                  ("volcano-scenic-6b", "The smoke plume over Cinderpeak Caldera, lit violet from inside by lightning."),
                  ("volcano-scenic-4a", "Three lava fountains erupt from a lava lake beside the stone fairway."),
                  ("volcano-tee-2", "The Cinderpeak Caldera trailhead sign, with a lava river running down the volcano behind it.")]),
    dict(slug="sunken-sanctuary", key="reef", name="Sunken Sanctuary", par=28,
         tagline="A reef trail on the sea floor that drops into the abyss.",
         clip="Sunken Sanctuary: the camera glides across the final green toward the flag and the giant pearl shell.",
         body=["Sunken Sanctuary plays out on the ocean floor. The trail starts in the Coral Gardens, passes the shipwreck on the Wreck Shelf and goes through the giant Shell Gateway.",
               "Then the reef falls away. A cliff drops to the Abyssal Gardens and the Pearl Sanctuary, where the last green sits in front of a giant shell holding a pearl. Hyper tubes through the reef skip whole loops of the trail, a side current nudges your ball, and stingrays and reef raptors patrol the sand."],
         points=[("Hyper tubes", "Send the ball through the reef to skip a loop of the trail."),
                 ("Shipwreck and shell arch", "Landmarks to steer by under the shafts of light."),
                 ("The abyss", "A cliff down to the darker, deeper half of the course.")],
         gallery=[("sanctuary-route-1a", "The sandy reef fairway of Sunken Sanctuary winding between kelp and coral under shafts of light."),
                  ("sanctuary-scenic-8b", "The final green of Sunken Sanctuary: a red flag in front of a giant shell holding a pearl."),
                  ("sanctuary-tee-5", "A stone lantern beside the reef fairway, with kelp and sunken ruins beyond."),
                  ("sanctuary-scenic-5a", "A deep blue hall of Sunken Sanctuary with glowing rings marking the hyper tubes.")]),
    dict(slug="jade-lantern-temple", key="temple", name="Jade Lantern Temple", par=24,
         tagline="Cherry blossoms, torii gates and a five-storey pagoda above the clouds.",
         clip="Jade Lantern Temple: cherry trees in blossom line the stone path toward the red pagoda.",
         body=["Jade Lantern Temple is a hillside temple above a sea of cloud. The race begins on a cedar approach and a moss garden, under cherry trees in full blossom and red torii gates.",
               "Ring the gong at the Wind Gate to lower the drawbridge over the gorge, follow the cliffside pilgrim path around its hairpin, and the five-storey pagoda comes into view on its terrace. The finish is in a courtyard beside the moon pond. Mind the raptors in the gardens."],
         points=[("The Wind Gate", "A gong drawbridge across a deep gorge."),
                 ("The pagoda", "Five storeys of red timber above the clouds."),
                 ("Lantern-lit paths", "Stone paths, cherry blossoms and torii gates all the way up.")]),
    dict(slug="lunar-links", key="moon", name="Lunar Links", par=34,
         tagline="A moon colony under a full Earth, on two levels joined by a cliff lift.",
         clip="Lunar Links: the lane curves across the grey lunar plain toward a moon base, with the Earth hanging in the black sky.",
         body=["The eighth course is on the Moon. Lunar Links starts on the upper rim of a colony, past the dish and the landing pads, with the Earth hanging in a black sky.",
               "Cross the rilles and drawbridges, then ride a working cliff lift 96 m down to the plain below and race across it to the rocket and the finish green. Lunar raptors walk the fairway and survey drones watch from above. Gravity is the same as everywhere else, so your swing still works."],
         points=[("96 m cliff lift", "A working lift carries the party down the great cliff."),
                 ("Earth overhead", "The best view in the campaign."),
                 ("Moon colony", "Landing pads, a dish, a rocket and lunar raptors.")],
         gallery=[("moon-scenic-1a", "Lunar Links: the lane crosses grey regolith toward a moon base, with the Earth in a black sky."),
                  ("moon-scenic-4a", "A gold lunar lander parked among craters on Lunar Links."),
                  ("moon-tee-6", "A launch gantry and lander on Lunar Links, with the Earth overhead."),
                  ("moon-scenic-2a", "The lane on Lunar Links curving past rock spires toward the base, under the Earth.")]),
]

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name} — Crazy Golf VR course {num} of 8</title>
    <meta name="description" content="{desc}">
    <link rel="canonical" href="{site}/courses/{slug}.html">
    <meta name="theme-color" content="#0a1d15">
    <link rel="icon" type="image/png" sizes="32x32" href="../favicon-32.png">
    <link rel="icon" type="image/png" sizes="192x192" href="../favicon.png">
    <link rel="apple-touch-icon" href="../apple-touch-icon.png">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Crazy Golf VR">
    <meta property="og:title" content="{name} — Crazy Golf VR">
    <meta property="og:description" content="{desc}">
    <meta property="og:url" content="{site}/courses/{slug}.html">
    <meta property="og:image" content="{site}/assets/img/course-{key}.jpg">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Bungee&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../assets/site.css?v=1.34c">
    <script src="../assets/site.js?v=1.34c" defer></script>
</head>
<body>
    <a class="skip-link" href="#main">Skip to content</a>

    <header class="nav is-solid" data-nav>
        <div class="container nav__bar">
            <a class="brand" href="../index.html" aria-label="Crazy Golf VR home">
                <picture>
                    <source srcset="../assets/img/logo-emblem-sm.webp" type="image/webp">
                    <img src="../assets/img/logo-emblem-sm.png" alt="" width="44" height="44">
                </picture>
                <span>Crazy Golf VR</span>
            </a>
            <button class="nav__toggle" type="button" aria-expanded="false" aria-controls="nav-menu" data-nav-toggle>
                <span class="nav__toggle-bar"></span><span class="nav__toggle-bar"></span><span class="sr-only">Menu</span>
            </button>
            <nav class="nav__menu" id="nav-menu" aria-label="Primary">
                <a href="../index.html">Home</a>
                <a href="../index.html#courses" aria-current="page">Courses</a>
                <a href="../index.html#modes">Modes</a>
                <a href="../privacy.html">Privacy Policy</a>
                <a class="btn btn--lime btn--sm" href="{store}" target="_blank" rel="noopener noreferrer">Get it on Quest</a>
            </nav>
        </div>
    </header>
"""

FOOT = """
    <footer class="footer">
        <div class="container footer__grid">
            <a class="brand" href="../index.html">
                <picture>
                    <source srcset="../assets/img/logo-emblem-sm.webp" type="image/webp">
                    <img src="../assets/img/logo-emblem-sm.png" alt="" width="40" height="40" loading="lazy">
                </picture>
                <span>Crazy Golf VR</span>
            </a>
            <nav class="footer__links" aria-label="Footer">
                <a href="{store}" target="_blank" rel="noopener noreferrer">Meta Quest Store</a>
                <a href="../privacy.html">Privacy Policy</a>
                <a href="../terms.html">Terms of Service</a>
                <a href="mailto:HarshvardhanV98@gmail.com">Contact</a>
            </nav>
            <p class="footer__legal">&copy; 2026 Crazy Golf VR. All rights reserved. Meta Quest is a trademark of Meta Platforms, Inc.</p>
        </div>
    </footer>
</body>
</html>
"""


def page(i, c):
    num = i + 1
    prev_c = COURSES[i - 1] if i > 0 else None
    next_c = COURSES[i + 1] if num < len(COURSES) else None
    e = escape
    out = [HEAD.format(name=e(c["name"]), num=num, desc=e(c["tagline"] + " Course " + str(num) + " of 8 in Crazy Golf VR for Meta Quest."),
                       site=SITE, slug=c["slug"], key=c["key"], store=STORE)]
    chip = (c["updated"] + " · " if c.get("updated") else "") + "Par " + str(c["par"])
    out.append(f"""
    <main id="main" class="course">
        <section class="container course__hero">
            <div class="course__media">
                <video autoplay muted loop playsinline preload="metadata" poster="../assets/img/course-{c['key']}.jpg" width="1280" height="720" aria-label="{e(c['clip'])}" data-hero-video>
                    <source src="../assets/video/course-{c['key']}.mp4" type="video/mp4">
                </video>
            </div>
            <div class="course__intro">
                <p class="course__crumb"><a href="../index.html#courses">All courses</a></p>
                <span class="showcase__num">Course {num:02d} <span>/ 08</span></span>
                <h1 class="course__name">{e(c['name'])}</h1>
                <p class="lede">{e(c['tagline'])}</p>
                <span class="chip">{e(chip)}</span>
            </div>
        </section>

        <section class="container course__body">
            <div class="course__text">
{chr(10).join(f"                <p>{e(p)}</p>" for p in c['body'])}
            </div>
            <ul class="course__points" aria-label="What to expect">
{chr(10).join(f"                <li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in c['points'])}
            </ul>
        </section>

        <section class="container course__facts" aria-label="Course facts">
            <div><strong>{num} / 8</strong><span>in the campaign</span></div>
            <div><strong>Par {c['par']}</strong><span>just for fun: strokes are unlimited</span></div>
            <div><strong>1–4</strong><span>players: solo, co-op or Versus</span></div>
            <div><strong>World</strong><span>leaderboard for the fastest time</span></div>
        </section>
""")
    if c.get("gallery"):
        items = "\n".join(f"""                <li><a class="gallery__item" href="../assets/img/gallery/{n}.jpg" data-gallery data-caption="{e(c['name'])}">
                    <img src="../assets/img/gallery/{n}-thumb.jpg" alt="{e(alt)}" width="640" height="360" loading="lazy">
                </a></li>""" for n, alt in c["gallery"])
        out.append(f"""
        <section class="container course__shots">
            <h2 class="course__h2">Screenshots from 1.34</h2>
            <ul class="gallery__grid">
{items}
            </ul>
            <dialog class="lightbox" data-lightbox aria-label="Screenshot viewer">
                <button class="lightbox__close" type="button" data-lightbox-close aria-label="Close">×</button>
                <button class="lightbox__nav lightbox__nav--prev" type="button" data-lightbox-prev aria-label="Previous screenshot">‹</button>
                <figure class="lightbox__figure">
                    <img data-lightbox-img src="" alt="">
                    <figcaption data-lightbox-caption></figcaption>
                </figure>
                <button class="lightbox__nav lightbox__nav--next" type="button" data-lightbox-next aria-label="Next screenshot">›</button>
            </dialog>
        </section>
""")
    def pager(label, other, cls):
        if not other:
            return f'<span class="course__pager-item {cls} is-empty"></span>'
        return (f'<a class="course__pager-item {cls}" href="{other["slug"]}.html"><span>{label}</span>'
                f'<strong>{e(other["name"])}</strong></a>')
    out.append(f"""
        <nav class="container course__pager" aria-label="More courses">
            {pager("Previous course", prev_c, "course__pager-item--prev")}
            {pager("Next course", next_c, "course__pager-item--next")}
        </nav>

        <section class="container course__cta">
            <h2 class="course__h2">Ready to race {e(c['name'])}?</h2>
            <div class="hero__actions">
                <a class="btn btn--lime btn--lg" href="{STORE}" target="_blank" rel="noopener noreferrer">Get it on Meta Quest</a>
                <a class="btn btn--ghost btn--lg" href="../index.html#courses">See all eight courses</a>
            </div>
        </section>
    </main>
""")
    out.append(FOOT.format(store=STORE))
    return "".join(out)


def main():
    root = Path(__file__).resolve().parent.parent
    (root / "courses").mkdir(exist_ok=True)
    for i, c in enumerate(COURSES):
        (root / "courses" / f"{c['slug']}.html").write_text(page(i, c), encoding="utf-8", newline="\n")
    print(f"wrote {len(COURSES)} course pages")


if __name__ == "__main__":
    main()
