from pagelib import *
X = [30, 199, 367, 536, 704]
roles = [("Administrator", "white"), ("Regional mgr", "soft"), ("Shift manager", "tint"), ("Shift manager", "tint"), ("Shift manager", "tint")]
top = ["Give access", "Set a rule", "Get the alert", "Decide", "Close it"]
first = ["Choose who may set rules", "Set one limit for a store", "Get repeats as one alert", "See what to do first", "Mark it as handled"]
smap = []
for i, x in enumerate(X):
    smap += [person(x + 4, 18, roles[i][1], .62), label(x + 40, 46, roles[i][0], "A"), box(x, 68, 146, 42, top[i], fill="soft", center=True), box(x, 132, 146, 56, first[i], fill="mint", hc="L", center=True)]
    if i < 4: smap.append(arrow(x + 150, 89, X[i + 1] - 4, 89))
C = [108, 274, 440, 606, 772]
cases = [("It works", "Says what happened and what to do first."), ("No data", "Says that nothing was checked, and since when."), ("Late data", "Shows the age of the data."), ("No permission", "Shows no data, and says who can give access."), ("Wrong person", "Lets them pass it on to the right one.")]
phones = []
for i, c in enumerate(C):
    phones += [phone(c - 42, 40, 84, 124, "white"), box(c - 76, 180, 152, 92, cases[i][0], [cases[i][1]], fill="mint50" if i == 0 else "white")]
PAGE = dict(
 level=2, accent="acceptance criteria", aud=["Module owners with a problem statement", "Analysts who write requests for builders"],
 agenda=["Stories, map, done", "your story map"],
 desc="Turn one problem into eight stories for several people, mark the first slice that works from end to end, and say exactly when a story is done.",
 sub="A builder can start from a problem, but they cannot finish without knowing what finished looks like. Stories divide the work into small pieces, each about one person. A map shows how the pieces join. Acceptance criteria say when a piece is done, including on the days when things go wrong. You leave with a map of eight stories and clear criteria for two of them.",
 intro_h2="Where this session sits",
 intro="Session 3 ended with one paragraph about a problem. Today you turn it into work that a team can build. The example is the redesign of Smart alerts at <strong>Lanternworks, a constructed software company</strong>. Its statement says that shift managers open alerts and do not know what to do next. Bring your own statement. You will need paper cards or sticky notes, or an empty slide.",
 win="A story map of eight stories with a line under the first slice. Two of the stories carry acceptance criteria: a short checklist that a builder, a tester and you would all read the same way. It covers the unhappy cases as well as the good day.",
 parts=[
  dict(covers="from problem to stories", h2="One problem, several people", mins=5,
   lede="A user story is one small need, told from the side of one person. The problem belongs to the shift manager. But the alert only reaches them because someone else set a rule, and a third person gave that someone access.",
   fig=fig("a4a", 366, "One problem page at the top with arrows to three people. The shift manager holds a bell and needs to know the first step. The regional manager has a dial and needs to set the rule. The client administrator stands by a door and needs to control who may change rules. The shift manager, who feels the problem, is in mint.", "one person feels the problem, two others must do their part first", [
     doc(405, 16, 70, 84, "white", 4), label(490, 52, "One problem", "H"), label(490, 70, "from session 3", "S"),
     arrow(396, 70, 190, 128), arrow(440, 106, 440, 134), arrow(484, 92, 690, 132),
     person(92, 144, "mint"), bell(150, 150, "mint"), person(376, 144, "tint"), dial(432, 142), person(676, 144, "tint"), door(738, 136),
     box(30, 230, 260, 88, "Shift manager", ["gets the alert", "I need to know what to do first."], fill="mint50"), box(310, 230, 260, 88, "Regional manager", ["sets the rules", "I need to choose what counts as unusual."]), box(590, 230, 260, 88, "Client administrator", ["controls access", "I need to choose who may change rules."]),
     label(30, 346, "Constructed roles. If you write stories only for the first person, the other two become a surprise.", "N")]),
   cards=[("live", "The shape of a story", 3, "<p>The GOV.UK Service Manual, a public guide for teams who build government services, uses three parts.</p>" + table(["Part", "It says", "Smart alerts"], [["As a", "Who", "As a shift manager"], ["I need to", "What they must be able to do", "I need to see the first thing to do"], ["So that", "Why it matters to them", "so that I can begin before the problem grows"]]) + "<p>The third part does the most work. If \"so that\" only repeats the need, you have not found the reason yet. Ask the person once more.</p>"),
     ("live", "Find the missing people", 2, "<p>Begin with the person in your problem statement. Then ask three questions about them.</p><ul><li>Who must do something <strong>before</strong> this can happen?</li><li>Who <strong>controls</strong> what they may see or change?</li><li>Who reads the result <strong>afterwards</strong>?</li></ul><p>For Smart alerts the answers were the regional manager, the client administrator, and the regional manager again. One person can have several roles. Write \"as a user\" nowhere, because it hides all of them.</p>"),
     ("self", "How big is one story?", 3, "<p>A good size is something the team can finish and show you within a few days. If a story contains \"and\", try to cut it there. \"Set a limit and have it approved\" is two stories, with two different people.</p><p>Cut by what a person can do, not by technical layer. \"Build the database table\" gives nobody anything to try. \"Set one limit for one store\" touches the table, the rule and the screen, and someone can use it.</p><p>Writing stories and specifications well is a craft of its own. <a href=\"https://phoebefu6.github.io/learn-requirements-specs-with-phoebe/\">Requirements and Specs</a> owns it. This session keeps to one module and the map that joins its stories.</p>")],
   story="<strong>The person nobody wrote for.</strong> At constructed Lanternworks, the first version of Smart alerts had stories for shift managers only. On the first morning at one client, nobody could create a rule, because nobody had been given permission. The administrator learned about the module from an angry phone call. One extra story would have prevented that call: \"As a client administrator, I need to choose who may set rules.\""),
  dict(covers="the story map and the first slice", h2="Put the stories on a map, then draw a line", mins=5,
   lede="A list of stories has no shape. A map puts the steps along the top, in the order they happen. The stories hang below the step they belong to. Now you can see a gap, and you can choose a thin first version that still works.",
   fig=fig("a4b", 358, "Story map with five steps along the top: give access, set a rule, get the alert, decide, close it. The role for each step is drawn above it: administrator, regional manager, then shift manager three times. The first row has one mint story under every step and sits above a line: the first slice. Below the line are three later stories: second person signs off, mute until a date, see which alerts helped.", "the first slice has one story under every step, so it works from end to end", smap + [
     line(30, 206, 850, 206, dash=True, color="#12594A"), label(30, 228, "ABOVE THE LINE: THE FIRST SLICE", "B"), label(850, 228, "BELOW: LATER SLICES", "A", "end"),
     box(199, 246, 146, 56, "A second person signs off", hc="L", center=True), box(367, 246, 146, 56, "Mute until a date", hc="L", center=True), box(704, 246, 146, 56, "See which alerts helped", hc="L", center=True),
     label(30, 336, "Constructed example. Read left to right for the order in time, and top to bottom for the order of building.", "N")]),
   cards=[("live", "Draw the line in three moves", 3, "<ol><li><strong>Choose one story under each step.</strong> Take the simplest one that lets the next step happen.</li><li><strong>Tell it aloud as one day.</strong> \"The administrator gives access. The regional manager sets one limit. The shift manager gets one alert, sees the first step, and marks it as handled.\" If you get stuck, a story is missing.</li><li><strong>Move everything else below.</strong> Below means later. It does not mean never.</li></ol><p>Take care with a slice that is wide in one step and empty in another. Five ways to set a rule and no way to receive an alert is a lot of work that nobody can use.</p>"),
     ("live", "The score and the map can disagree", 2, "<p>\"Mute until a date\" scored 400 in session 2, the second highest. It still sits below the line, because the day works without it. It goes at the front of the second slice.</p><p>Sign-off is below the line too, although some clients need it. So the first slice goes to clients who do not, and those who do are told the order. The score says what is worth doing. The map says what must exist for anything to work.</p>"),
     ("self", "Use the map to find what is missing", 2, "<p>Read the top row to somebody who does the job. Ask, \"What happens between these two?\" For Smart alerts, a shift manager said, \"I check if my colleague is already on it.\" That became a ninth card, below the line. It had been in nobody's notes.</p><p>Keep the map where people can see it. When a new request arrives, ask where it hangs. A request that fits under no step may belong to another module, so check the edge in your charter.</p>")],
   story="<strong>Where the map comes from.</strong> Story mapping was made popular by Jeff Patton in 2008, according to the Open Practice Library, a public collection of team practices. Teams lay the stories out as a journey, then cut the backlog into releases across it. The backlog is the list of work not done yet. Teams had lists before, and a list can be sorted by importance. A list does not show you that step three is empty."),
  dict(covers="when a story is done", h2="It's done when", mins=5,
   lede="\"Show the next step\" sounds clear until two people build it. Acceptance criteria are the checks that decide whether a story is finished. Most of them should be about the days when something is missing, late or wrong.",
   fig=fig("a4c", 322, "Five phone screens for one story. It works: a mint bell and a button. No data: a chart line that stops. Late data: a clock. No permission: a closed door. Wrong person: a red figure. Under each is one line that says what the alert must do in that case. Only one of the five is the good day.", "one good day, and four others that will also happen", phones + [
     bell(88, 62, "mint", .85), bar(84, 124, 48, 16, "mint"),
     path("M248 122 L256 100 L264 112 L272 90"), path("M276 90 L300 90", dash=True, color="#565A7A"),
     dot(440, 98, 23, "tint"), path("M440 98 L440 82 M440 98 L452 104"),
     door(582, 62, True, "tint", .88), person(753, 64, "red", .88),
     label(30, 302, "Constructed example for one story: see what to do first. Each line can be tested by someone who did not build it.", "N")]),
   cards=[("live", "Write checks, not wishes", 3, "<p>GOV.UK describes acceptance criteria as \"a list of outcomes that you use as a checklist\", and begins them with \"it's done when\". Each line should have a clear yes or no.</p>" + table(["A wish", "A check"], [["The alert is easy to understand", "The first line names the store and what is wrong"], ["The next step is helpful", "One action is shown, taken from the rule that fired"], ["It is fast", "The alert arrives within 5 minutes of the data"], ["It handles errors", "If the rule has no action, the alert says who to ask"]]) + "<p>Describe what a person sees. Leave the method to the data engineer, who may know a better one. The 5 minutes is a constructed limit: agree yours with them.</p>"),
     ("live", "Four unhappy cases to ask about every time", 2, "<ul><li><strong>No data.</strong> Silence looks like good news. Say that nothing was checked.</li><li><strong>Late data.</strong> An alert about this morning can be wrong by now. Show the time.</li><li><strong>No permission.</strong> Show nothing private, and name the person who can help.</li><li><strong>Wrong person.</strong> They changed stores or they are on leave. Give them a way to pass it on.</li></ul><p>Ask about all four even when they seem unlikely, because your module depends on data and access that other people own. You will design the screens for them in session 8.</p>"),
     ("self", "How many criteria are enough?", 2, "<p>Four to seven for most stories. With two, you have probably described only the good day. With fifteen, you probably have two stories in one, so return to the map and cut.</p><p>Write them with the people who build and test. Ask the tester, \"How would you break this?\" and write down the answer. New criteria that appear during building are normal. Add them in the open, and say what moves to a later slice to make room.</p>")],
   story="<strong>The case that must never happen.</strong> Amazon's guidance for software that serves many companies warns that \"a user could be authenticated and authorized, and still access the resources of another tenant\". A tenant is one client company inside a shared system. So signing in correctly is not enough. The constructed Lanternworks team put a line on every story that shows data: \"It's done when a person at one client can never see another client's alert, even with a copied link.\"")],
 demo=dict(h2="Build your map and two checklists", lede="Use cards or an empty slide. Start from your problem statement and finish with eight stories, one line, and two stories that a builder could start tomorrow.",
  fig=fig("a4d", 334, "A problem page leads to a large map in the centre: five steps along the top, five mint cards above a dashed line and three white cards below it. Two of the mint cards lead to two checklists with ticks on the right.", "one problem, eight cards, one line, two checklists", [
     doc(40, 96, 84, 104, "tint", 5), label(82, 228, "Your problem", "H", "middle"), label(82, 246, "one paragraph", "S", "middle"), arrow(134, 148, 190, 148),
     box(200, 36, 420, 224, "", rx=14)] +
     [bar(218 + i * 78, 54, 70, 22, "soft") for i in range(5)] + [bar(218 + i * 78, 94, 70, 50, "mint") for i in range(5)] + [line(212, 164, 608, 164, dash=True, color="#12594A")] + [bar(218 + i * 78, 184, 70, 50, "white") for i in (1, 2, 4)] + [
     label(410, 284, "Your map: five steps, eight stories, one line", "H", "middle"),
     path("M625 112 L692 84", arrow=True), path("M625 136 L692 180", arrow=True),
     doc(700, 32, 84, 96, "mint", 0), doc(700, 148, 84, 96, "mint", 0)] +
     [path(f"M712 {y} L717 {y+6} L726 {y-5} M734 {y} L768 {y}") for y in (60, 80, 100, 176, 196, 216)] + [
     label(742, 284, "Two checklists", "B", "middle"), label(742, 302, "it's done when", "S", "middle"),
     label(30, 320, "Write the good day first, then the four unhappy cases.", "N")]),
  steps=[("<strong>Write the steps and the people.</strong> Five minutes. Four to six steps along the top, in order of time. Write the role above each step. If one role has every step, look again for the people who come before and after.", "★ Smart alerts, the top row", """
Give access      Client administrator
Set a rule       Regional manager
Get the alert    Shift manager
Decide           Shift manager
Close it         Shift manager""".lstrip("\n")),
   ("<strong>Write eight stories and hang them.</strong> Seven minutes. Use \"As a, I need to, so that\". Short titles go on the cards. Write at least three in full.", "★ Smart alerts, three of the eight", """
As a client administrator, I need to choose who may set rules,
  so that nobody changes alerts for a store they do not run.
As a regional manager, I need to set one limit for a store,
  so that its manager hears only about what matters there.
As a shift manager, I need to see what to do first,
  so that I can begin before the problem grows."""),
   ("<strong>Draw the line.</strong> Three minutes. One story under every step stays above it. Tell the day aloud to your partner. They stop you when a step is missing.", "★ Smart alerts, the slice", """
Above   Choose who may set rules. Set one limit. Get repeats as
        one alert. See what to do first. Mark it as handled.
Below   Mute until a date. A second person signs off.
        See which alerts helped."""),
   ("<strong>Write criteria for two stories.</strong> Seven minutes. Two lines for the good day, then one for each unhappy case that fits. Swap, and let your partner look for a line they could argue about.", "★ Smart alerts, see what to do first", """
It's done when:
- the first line names the store and what is wrong
- one action is shown, taken from the rule that fired
- if the data is missing, the regional manager is told that
  nothing was checked, and since when
- if the data is over 2 hours old, the alert shows its age
- a person without access sees no data, and sees who to ask
- the wrong person can pass it on, and the record shows both""")],
  bad=("A story that nobody can finish", "As a user, I need a better alerting experience so that alerts are\nbetter. Done when: it works and the client is happy.")),
 home_h2="Before session 5", home=["Read your map to one person from each role. Ask what happens between the steps. Add what is missing.", "Give your two checklists to the person who will build them. Ask which line they could read in two ways. Rewrite it.", "Ask a tester, or a careful colleague, how they would break the first slice. Turn one answer into a new line.", "Mark every step where the person leaves your module and uses another one. Bring the marks to session 5."],
 quiz=[dict(q="A team plans a first slice with four ways to set a rule and no way to mark an alert as handled. What is wrong with it?", a=3, o=["It has too few stories to be worth a release", "It should begin with the shift manager", "Setting a rule is always a later story", "It is deep in one step and empty in another"], why="A first slice should pass through every step, even if each step is very simple. Four ways to set a rule do not help anyone when the day stops before its end."),
  dict(q="Which line is the strongest acceptance criterion?", a=1, o=["The alert is clear and useful for every shift manager", "If the data is over 2 hours old, the alert shows its age", "The service reads the time from the pipeline table", "The team has tested all of the important cases"], why="Anyone can check it and answer yes or no, and it covers a bad day. The first is a wish, the third tells the engineer how to build, and the last describes the team's work instead of what a person sees."),
  dict(q="\"Mute until a date\" has the second highest score but is not needed for the day to work. Where does it go?", a=2, o=["In the first slice, because the score decides", "Out of the map, because it did not fit", "Below the line, at the front of the next slice", "Above the line, in place of marking as handled"], why="The map decides what must exist first, and the score helps to order what follows. Putting it in place of \"mark it as handled\" would leave the last step empty.")],
 sources=[(1, "As a, I need to, so that; it's done when", "GOV.UK Service Manual, Writing user stories, 2016, read at source"), (1, "Story mapping and slicing into releases", "Open Practice Library, 2017, read at source. It credits Jeff Patton, 2008"), (1, "Signed in and still able to reach another client's data", "AWS SaaS Architecture Fundamentals, marked by AWS as a historical reference, read at source"), (0, "Lanternworks, its roles, stories and criteria", "Constructed for teaching"), (0, "The four unhappy cases and the number of criteria", "Working practice, not an industry standard")],
 cheat=[("Story", "As a (who), I need to (what), so that (why)."), ("Missing people", "Who acts before, who controls access, who reads it after?"), ("The map", "Steps along the top in order of time. Stories below."), ("First slice", "One simple story under every step. Tell it as one day."), ("It's done when", "Checks with a yes or no, about what a person sees."), ("Unhappy cases", "No data, late data, no permission, wrong person.")],
 next="Your map stops at the edge of your module, and the shift manager's day does not. Session 5 follows them across the other modules and looks for the places where they get lost.")
