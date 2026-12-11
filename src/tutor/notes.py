"""Bundled fictional study notes for the AI Tutor & Quiz Generator.

The course is "Astronomy of the Verdian System" -- a completely invented
planetary system. Every fact is fictional, so every generated question has
a verifiable answer inside these notes and the project makes no real-world
claims. Each fact carries:

- ``question``: a short-answer question whose answer is ``answer``.
- ``sentence``: the source sentence in the notes; it contains ``answer``
  verbatim, which is what makes fill-in-the-blank generation possible.
- ``tempting``: the most plausible wrong answer, mapped to a named
  misconception with a targeted explanation.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Fact:
    skill: str
    question: str
    answer: str
    sentence: str
    tempting: str
    misconception: str
    explanation: str


SKILLS: tuple[str, ...] = (
    "planets",
    "moons",
    "stars",
    "orbits",
    "telescopes",
    "missions",
)

FACTS: tuple[Fact, ...] = (
    # --- planets ---------------------------------------------------------
    Fact(
        skill="planets",
        question="Which planet in the Verdian system is closest to its sun?",
        answer="Pyra",
        sentence="Pyra is the planet closest to the Verdian sun.",
        tempting="Verdia",
        misconception="home_planet_first",
        explanation="Verdia is the third planet from the sun, not the first; Pyra orbits closest.",
    ),
    Fact(
        skill="planets",
        question="Which planet is known for its wide ice rings?",
        answer="Cryon",
        sentence="Cryon is known for its wide ice rings.",
        tempting="Pyra",
        misconception="rings_belong_to_nearest",
        explanation="Pyra has no rings at all; the wide ice rings belong to Cryon.",
    ),
    Fact(
        skill="planets",
        question="On which planet is the city of Portside located?",
        answer="Verdia",
        sentence="The city of Portside is located on Verdia.",
        tempting="Cryon",
        misconception="port_city_on_ringed_planet",
        explanation="Portside is a coastal city on Verdia; Cryon is a ringed ice giant with no cities.",
    ),
    Fact(
        skill="planets",
        question="Which planet has the longest day in the Verdian system?",
        answer="Dunara",
        sentence="Dunara has the longest day in the Verdian system, at 61 hours.",
        tempting="Cryon",
        misconception="biggest_planet_longest_day",
        explanation="Cryon is the largest planet, but Dunara rotates slowest, so Dunara has the longest day.",
    ),
    Fact(
        skill="planets",
        question="Which planet is famous for its red deserts?",
        answer="Rustica",
        sentence="Rustica is famous for its red deserts.",
        tempting="Dunara",
        misconception="desert_means_long_day",
        explanation="Dunara is a pale dune world; the red deserts are on Rustica.",
    ),
    # --- moons -----------------------------------------------------------
    Fact(
        skill="moons",
        question="What is the name of Verdia's only moon?",
        answer="Lunara",
        sentence="Lunara is the only moon of Verdia.",
        tempting="Selene",
        misconception="moon_named_selene",
        explanation="Selene is a moon of Cryon; Verdia's only moon is Lunara.",
    ),
    Fact(
        skill="moons",
        question="Which moon of Cryon has liquid methane lakes?",
        answer="Selene",
        sentence="Selene, a moon of Cryon, has liquid methane lakes.",
        tempting="Lunara",
        misconception="all_moons_belong_to_verdia",
        explanation="Lunara orbits Verdia and is dry rock; the methane lakes are on Selene, around Cryon.",
    ),
    Fact(
        skill="moons",
        question="Which moon is famous for its ice volcanoes?",
        answer="Frostine",
        sentence="Frostine is famous for its ice volcanoes.",
        tempting="Selene",
        misconception="cold_moon_means_volcanoes",
        explanation="Selene has methane lakes, not volcanoes; the ice volcanoes are on Frostine.",
    ),
    Fact(
        skill="moons",
        question="How many moons does Rustica have?",
        answer="two",
        sentence="Rustica has two small moons.",
        tempting="one",
        misconception="every_planet_one_moon",
        explanation="Verdia has one moon, but Rustica has two.",
    ),
    Fact(
        skill="moons",
        question="Which moon has the thickest atmosphere in the Verdian system?",
        answer="Selene",
        sentence="Selene has the thickest atmosphere of any moon in the Verdian system.",
        tempting="Frostine",
        misconception="volcanoes_make_atmosphere",
        explanation="Frostine's volcanoes are thin ice geysers; Selene holds the thickest moon atmosphere.",
    ),
    # --- stars -----------------------------------------------------------
    Fact(
        skill="stars",
        question="What is the name of the Verdian system's sun?",
        answer="Solara",
        sentence="Solara is the sun at the centre of the Verdian system.",
        tempting="Pyra",
        misconception="nearest_planet_is_the_sun",
        explanation="Pyra is a planet orbiting the sun; the sun itself is Solara.",
    ),
    Fact(
        skill="stars",
        question="Which star is the brightest in Verdia's night sky after Solara?",
        answer="Vesper",
        sentence="Vesper is the brightest star in Verdia's night sky after Solara.",
        tempting="Solara",
        misconception="sun_counts_as_night_star",
        explanation="Solara is the sun and is not visible at night; the brightest night star is Vesper.",
    ),
    Fact(
        skill="stars",
        question="What colour is the star Vesper?",
        answer="blue-white",
        sentence="Vesper is a blue-white star.",
        tempting="red",
        misconception="bright_means_red",
        explanation="Vesper shines blue-white; the red star in the notes is Ember.",
    ),
    Fact(
        skill="stars",
        question="Which star is a red giant in the Verdian sky?",
        answer="Ember",
        sentence="Ember is a red giant star visible from Verdia.",
        tempting="Vesper",
        misconception="brightest_is_red_giant",
        explanation="Vesper is blue-white; the red giant is Ember.",
    ),
    Fact(
        skill="stars",
        question="Which two stars form the double star called the Twins?",
        answer="Castor Minor and Pollux Minor",
        sentence="The Twins are the double star Castor Minor and Pollux Minor.",
        tempting="Vesper and Ember",
        misconception="two_brightest_are_twins",
        explanation="Vesper and Ember are single stars; the Twins are Castor Minor and Pollux Minor.",
    ),
    # --- orbits ----------------------------------------------------------
    Fact(
        skill="orbits",
        question="How long does Verdia take to orbit Solara once?",
        answer="412 days",
        sentence="Verdia takes 412 days to orbit Solara once.",
        tempting="365 days",
        misconception="earth_year_assumed",
        explanation="365 days is Earth's year; a Verdian year lasts 412 days.",
    ),
    Fact(
        skill="orbits",
        question="Which planet has the most tilted axis in the Verdian system?",
        answer="Cryon",
        sentence="Cryon has the most tilted axis in the Verdian system.",
        tempting="Verdia",
        misconception="home_planet_most_tilted",
        explanation="Verdia's tilt is modest; Cryon rolls almost on its side.",
    ),
    Fact(
        skill="orbits",
        question="What shape is the orbit of the comet called Longtail?",
        answer="a long ellipse",
        sentence="The comet Longtail follows a long ellipse around Solara.",
        tempting="a circle",
        misconception="all_orbits_are_circles",
        explanation="Planets orbit in near-circles, but Longtail's orbit is a long ellipse.",
    ),
    Fact(
        skill="orbits",
        question="How often does the comet Longtail return to the inner system?",
        answer="every 76 years",
        sentence="The comet Longtail returns to the inner system every 76 years.",
        tempting="every 412 days",
        misconception="comet_period_equals_year",
        explanation="412 days is Verdia's year; Longtail returns only every 76 years.",
    ),
    Fact(
        skill="orbits",
        question="Which planet orbits Solara in the opposite direction to the others?",
        answer="Dunara",
        sentence="Dunara orbits Solara in the opposite direction to the other planets.",
        tempting="Rustica",
        misconception="desert_planet_retrograde",
        explanation="Rustica orbits normally; Dunara is the retrograde planet.",
    ),
    # --- telescopes ------------------------------------------------------
    Fact(
        skill="telescopes",
        question="What is the name of Verdia's largest ground telescope?",
        answer="Giant Eye",
        sentence="The Giant Eye is Verdia's largest ground telescope.",
        tempting="Sky Lantern",
        misconception="lantern_is_largest",
        explanation="The Sky Lantern is a small school telescope; the largest is the Giant Eye.",
    ),
    Fact(
        skill="telescopes",
        question="Where is the Giant Eye telescope built?",
        answer="on Mount Alta",
        sentence="The Giant Eye telescope is built on Mount Alta.",
        tempting="in Portside",
        misconception="telescope_in_capital",
        explanation="Portside is a coastal city with cloudy skies; the Giant Eye sits on Mount Alta.",
    ),
    Fact(
        skill="telescopes",
        question="Which telescope is a space telescope orbiting Verdia?",
        answer="Orbital One",
        sentence="Orbital One is a space telescope orbiting Verdia.",
        tempting="Giant Eye",
        misconception="largest_is_in_space",
        explanation="The Giant Eye is on a mountain; the space telescope is Orbital One.",
    ),
    Fact(
        skill="telescopes",
        question="What does the Sky Lantern telescope mainly observe?",
        answer="comets",
        sentence="The Sky Lantern telescope mainly observes comets.",
        tempting="moons",
        misconception="small_telescope_watches_moons",
        explanation="The Sky Lantern is a comet-watching telescope, not a moon watcher.",
    ),
    Fact(
        skill="telescopes",
        question="Which telescope first photographed the rings of Cryon up close?",
        answer="Orbital One",
        sentence="Orbital One first photographed the rings of Cryon up close.",
        tempting="Giant Eye",
        misconception="ground_telescope_close_up",
        explanation="The Giant Eye can only see Cryon from afar; Orbital One took the close-up ring photos.",
    ),
    # --- missions --------------------------------------------------------
    Fact(
        skill="missions",
        question="What was the first mission to land on Lunara?",
        answer="Moonstep One",
        sentence="Moonstep One was the first mission to land on Lunara.",
        tempting="Orbital One",
        misconception="telescope_landed_on_moon",
        explanation="Orbital One is a telescope that never lands; Moonstep One landed on Lunara.",
    ),
    Fact(
        skill="missions",
        question="Which mission first flew past Cryon's rings?",
        answer="Ringrunner",
        sentence="Ringrunner was the first mission to fly past Cryon's rings.",
        tempting="Moonstep One",
        misconception="moon_mission_flew_to_cryon",
        explanation="Moonstep One only went to Lunara; Ringrunner flew to Cryon.",
    ),
    Fact(
        skill="missions",
        question="Which mission carried the first Verdian crew to Rustica?",
        answer="Red Voyage",
        sentence="Red Voyage carried the first Verdian crew to Rustica.",
        tempting="Ringrunner",
        misconception="ring_mission_carried_crew",
        explanation="Ringrunner was an uncrewed flyby; the crewed Rustica mission was Red Voyage.",
    ),
    Fact(
        skill="missions",
        question="How long did the Red Voyage crew stay on Rustica?",
        answer="40 days",
        sentence="The Red Voyage crew stayed on Rustica for 40 days.",
        tempting="412 days",
        misconception="stay_lasts_a_year",
        explanation="412 days is a full Verdian year; the crew stayed 40 days.",
    ),
    Fact(
        skill="missions",
        question="Which mission is planned to visit Frostine's ice volcanoes?",
        answer="Frostwalker",
        sentence="Frostwalker is the planned mission to Frostine's ice volcanoes.",
        tempting="Red Voyage",
        misconception="rustica_crew_visits_frostine",
        explanation="Red Voyage went to Rustica; Frostwalker is the Frostine mission.",
    ),
)


def facts_for_skill(skill: str) -> tuple[Fact, ...]:
    """Return all facts for one skill, in note order."""
    return tuple(f for f in FACTS if f.skill == skill)


def validate_notes() -> list[str]:
    """Return a list of consistency problems with the bundled notes.

    An empty list means every fact is usable for generation: the answer
    appears verbatim in the source sentence, the tempting distractor
    differs from the answer, and every skill has at least four facts
    (enough for one correct answer plus three distinct distractors).
    """
    problems: list[str] = []
    for fact in FACTS:
        if fact.answer not in fact.sentence:
            problems.append(f"answer not in sentence: {fact.question!r}")
        if fact.tempting == fact.answer:
            problems.append(f"tempting equals answer: {fact.question!r}")
        if not fact.misconception or not fact.explanation:
            problems.append(f"missing misconception: {fact.question!r}")
    for skill in SKILLS:
        if len(facts_for_skill(skill)) < 4:
            problems.append(f"skill {skill!r} has fewer than 4 facts")
    return problems
