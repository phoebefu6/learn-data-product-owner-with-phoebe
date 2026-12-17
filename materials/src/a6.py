from pagelib import *


def words(x, y, w, h, lines, cls="I"):
    return "", box(x, y, w, h, "", lines, lc=cls)[1]


FX = [30, 240, 450, 660]
PAGE = dict(
 level=3, accent="one page", aud=["Module owners with a journey map", "Analysts who work with data engineers"],
 agenda=["The edge, the contract, the failures", "your page and contract"],
 desc="Draw your module on one page, write a contract for what comes in and goes out, and decide what people see when something fails.",
 sub="You do not need to code to explain how your module works. You need to say what comes in, what happens to it, what goes out, and where things are kept. Then you write down what your module promises its neighbours, and what people see when a promise is broken. You leave with one page that a data engineer can correct and a client can follow.",
 intro_h2="Where this session sits",
 intro="Session 5 showed trouble at the handovers between modules. Here you draw your module and turn two of those handovers into written promises. The example is Smart alerts at <strong>Lanternworks, a constructed software company</strong>; its times, checks and messages are constructed too. This session describes a module. Choosing between different technical designs is a separate skill, taught in <a href=\"https://phoebefu6.github.io/learn-system-design-with-phoebe/\">System Design</a>.",
 win="A one-page architecture of your module, a contract for one input and one output, and failure lines that say what the user sees when something goes wrong. A data engineer has read it and corrected at least one thing.",
 parts=[
  dict(covers="the edge, drawn for someone who does not code", h2="Draw what comes in, what happens, what goes out", mins=5,
   lede="Architecture means the parts of a system and how they connect. For a module owner, four questions are enough: what comes in, what does it do, what goes out, and where are things kept?",
   fig=fig("a6a", 358, "Smart alerts as a drawn system. A data drum from Analytics holding crates fit to sell feeds the rules, drawn as a dial, inside the module's edge. The rules feed a bell, which is delivery. Access control, drawn as a person, tells the bell who may hear. The bell sends an alert to a phone held by the shift manager. What they did comes back to a record drum inside the edge, and a copy goes to Logs.", "follow one milk alert from the data drum to the phone, and back to the record", [
     label(30, 24, "COMES IN", "A"), label(240, 24, "SMART ALERTS DOES THE WORK", "A"), label(650, 24, "GOES OUT", "A"),
     box(240, 38, 370, 272, "", fill="mint50", rx=18),
     stack(40, 92, 84, 64), label(82, 176, "Analytics", "L", "middle"), label(82, 191, "crates fit to sell", "S", "middle"),
     person(60, 204), label(82, 288, "Access control", "L", "middle"), label(82, 303, "who may hear", "S", "middle"),
     label(320, 64, "1 · Rules", "H", "middle"), label(320, 79, "is this unusual?", "S", "middle"), dial(285, 90, "mint"),
     label(448, 64, "2 · Delivery", "H", "middle"), label(448, 79, "who hears, and where", "S", "middle"), bell(424, 97, "mint"),
     arrow(128, 125, 279, 125), arrow(360, 125, 420, 125), arrow(474, 125, 644, 125),
     path("M108 236 L448 236 L448 158", arrow=True),
     stack(506, 196, 80, 62, "mint"), label(546, 280, "3 · Record", "H", "middle"), label(546, 295, "who did what", "S", "middle"),
     phone(650, 66, 56, 100), person(744, 84, "soft"), label(766, 170, "shift manager", "L", "middle"),
     path("M678 170 L678 212 L592 212", arrow=True), label(690, 206, "what they did", "S"),
     arrow(590, 244, 764, 244), stack(770, 216, 76, 60), label(808, 296, "Logs", "L", "middle"), label(808, 311, "keeps a copy", "S", "middle"),
     label(30, 342, "Smart alerts also reads events from Logs. One page may leave a detail out, as long as it says so.", "N")]),
   cards=[("live", "Follow one thing through the drawing", 3, "<p>Do not explain the boxes. Pick one real item and follow it. Here is one milk alert.</p>" + table(["Time", "What happens", "Where it is kept"], [
       ["5:30", "Analytics finishes the count: 12 crates fit to sell", "Analytics"],
       ["6:08", "The rule compares 12 with the usual level for that hour", "The rule and its level: Smart alerts"],
       ["6:10", "Delivery finds who is on shift and sends one alert", "Names and roles: Access control"],
       ["6:57", "In the new design, the manager marks it \"ordered\"", "The record: Smart alerts, with a copy in Logs"]]) + "<p>If you cannot say what happens at one of the steps, you have found your first question for the data engineer.</p>"),
     ("live", "Where things are kept is a decision", 2, "<p>Copying the list of shift managers into Smart alerts would make the module faster to build. It would also make two lists. When someone leaves, one list is updated and the other still sends them alerts.</p><p>For each thing you use, name the one place that holds the true version. Your module asks that place, or keeps a copy with a date on it.</p>"),
     ("self", "Words a data engineer will use", 3, table(["Word", "Plain meaning"], [
       ["Source", "Where the data comes from"],
       ["Batch", "Data moved in groups, for example every morning at 5:00"],
       ["Streaming", "Data moved as it happens, one event at a time"],
       ["API", "A fixed way for one program to ask another for something"],
       ["Queue", "A waiting line, so that nothing is lost when one part is busy"],
       ["Schema", "The list of columns, with the type of each one"]]) + "<p>You do not have to choose between these. You have to say what the person needs. \"The manager must know by 6:15\" helps the engineer choose. \"We need streaming\" skips the reason.</p>")],
   story="<strong>The question that a drawing found.</strong> At constructed Lanternworks, the module owner drew this page in ten minutes and followed one alert along it. At the bell they stopped: who hears if the shift manager is on holiday? Nobody in the room knew. The answer was that the alert went to an empty phone. It took one drawing to see it, and it had been true since the first version."),
  dict(covers="the promise between modules", h2="A contract says what both sides can count on", mins=5,
   lede="A data contract is a written promise about data that passes from one module to another. It says what the data means, when it arrives, how good it is, who to call, and what happens before it changes.",
   fig=fig("a6b", 376, "Analytics on the left, with its owner and a data drum, is wired to a wall socket. Smart alerts on the right, with its owner and a bell, is wired to a plug. In the gap between socket and plug a dashed line leads down to the contract, a page with six promises: name, meaning, freshness, quality, who to call, and change.", "the plug fits because both sides agreed on six lines", [
     label(102, 28, "GIVES", "A", "middle"), label(778, 28, "USES", "A", "middle"),
     person(80, 44), label(102, 128, "Analytics owner", "L", "middle"), stack(200, 50, 84, 70, "soft"), line(288, 85, 345, 85),
     socket(345, 32, "mint", 1.8), bell(584, 68, "soft", 1.0), person(756, 44), label(778, 128, "Smart alerts owner", "L", "middle"), line(640, 92, 746, 92, dash=True), line(148, 92, 194, 92, dash=True),
     path("M440 34 L440 160", dash=True, arrow=True),
     box(30, 166, 820, 162, "", fill="mint50", rx=14), label(46, 187, "THE CONTRACT: WHAT SITS IN THE GAP", "B"),
     box(46, 198, 252, 54, "Name", ["crates_fit_to_sell, per store"]), box(314, 198, 252, 54, "Meaning", ["not past date, not damaged"]), box(582, 198, 252, 54, "Freshness", ["ready by 5:30 every day"]),
     box(46, 264, 252, 54, "Quality", ["every store, no negative counts"]), box(314, 264, 252, 54, "Who to call", ["the Analytics channel, from 5:00"]), box(582, 264, 252, 54, "Change", ["notice first, then a new version"]),
     label(30, 354, "Constructed contract. Each line answers a question that used to be asked at 6:20 in the morning.", "N")]),
   cards=[("live", "Six lines, and the trouble each one prevents", 3, table(["Line", "The promise", "Without it"], [
       ["Name", "One name for the table and each column", "Two teams use \"stock\" for different things"],
       ["Meaning", "Crates not past date and not damaged", "12 on one screen, 31 on the other"],
       ["Freshness", "Ready by 5:30 every day", "An alert about yesterday"],
       ["Quality", "Every store present, no count below zero", "A store with no data looks like a store with no problem"],
       ["Who to call", "A channel and a time to reply", "Someone searches for a name at 6:20"],
       ["Change", "Notice before anything breaks", "A column disappears on a Monday"]]) + "<p>A promise needs a check. If nobody measures whether the table is ready by 5:30, the line is a hope.</p>"),
     ("live", "Three sizes of change", 2, "<p>Software teams number their versions with three parts, such as 2.1.0. The public rules are at semver.org. They were written for software, and many of the same ideas help with data.</p>" + table(["Size", "The rule says", "For our table"], [
       ["Major: 2.1.0 to 3.0.0", "\"when you make incompatible API changes\"", "\"Fit to sell\" now leaves out reserved crates"],
       ["Minor: 2.1.0 to 2.2.0", "new features \"in a backward compatible manner\"", "A new column, delivery date, is added"],
       ["Patch: 2.1.0 to 2.1.1", "\"backward compatible bug fixes\"", "One store's count was wrong and is corrected"]]) + "<p>A change of meaning is a major change even when every column keeps its name. No error appears, and every alert is slightly wrong.</p>"),
     ("self", "Is there a standard form?", 3, "<p>Yes. The Open Data Contract Standard is a public template, looked after by a project called Bitol. Its sections include Schema, Data Quality, Support &amp; Communication Channels, Pricing, Team, Roles, and Service-Level Agreement (a promise about times and levels of service).</p><p>Our six lines are a short version for a first conversation. Name and meaning belong to Schema. Freshness belongs to Service-Level Agreement. If your company already uses the full standard, use it. How to write change notices that people read is covered in <a href=\"https://phoebefu6.github.io/learn-api-docs-changelogs-with-phoebe/\">API Docs and Changelogs</a>.</p>")],
   story="<strong>Warn first, remove later.</strong> The rules at semver.org say what to do before you take something away: \"there should be at least one minor release that contains the deprecation\". Deprecation means marking a thing as \"still works, will be removed\". For a module owner this becomes a simple habit. Your neighbours should hear about a removal while the old version is still working."),
  dict(covers="what the user sees when something breaks", h2="Decide what people see when it fails", mins=5,
   lede="Every module fails at some point. You cannot prevent all of it, and you can decide what the person sees. The worst choice is to show nothing, because silence looks the same as \"all is well\".",
   fig=fig("a6c", 384, "Four failures and what the user sees for each. Late data, a drum with a dashed empty one beside it: the alert says the count is from last night and asks to check the shelf. Missing data, a page with few lines: no count for your store today, the data team knows. Wrong person, a person at a closed door: this alert is for another store, no details shown. Module down, a grey bell on its own with no waves: an email says alerts are off since 5:40, use the stock list. Below, a red panel: showing nothing looks like good news.", "four failures, four messages, and no silence", [
     stack(62, 34, 62, 56, "soft"), path("M134 43 L134 81 C134 93 190 93 190 81 L190 43 C190 31 134 31 134 43 Z", dash=True),
     doc(300, 24, 60, 74, "soft", 1), person(482, 30, "soft"), door(552, 24), bell(731, 34, "white"), path("M722 94 L790 34", color="#991B1B", w=3)] +
     [i for x, n in zip(FX, ["Late data", "Missing data", "Wrong person", "Module down"]) for i in (label(x + 95, 124, n, "H", "middle"), arrow(x + 95, 132, x + 95, 154), screen(x, 160, 190, 132, "mint50"))] + [
     label(42, 198, "Milk is low", "L"), words(30, 204, 190, 80, ["This count is from last night. Check the shelf before you order."]),
     label(252, 198, "No count today", "L"), words(240, 204, 190, 80, ["Your store's data did not arrive. The data team knows. Next news at 7:00."]),
     label(462, 198, "Not your store", "L"), words(450, 204, 190, 80, ["This alert is for another team. Ask your manager if you need access."]),
     label(672, 198, "Email: alerts are off", "L"), words(660, 204, 190, 80, ["Off since 5:40. Use the stock list until we write again."]),
     box(30, 310, 820, 48, "The wrong way: show nothing", ["The manager thinks: no alert, so no problem. They find the empty shelf at 9:00."], fill="red", hc="R")]),
   cards=[("live", "One line for each failure", 3, table(["What fails", "What the module does", "Who is told"], [
       ["Data is late", "Sends the alert with the older count and its time", "Analytics, at 5:45"],
       ["Data is missing", "Sends no guess. Says that the count is missing", "Analytics and Pipelines"],
       ["Wrong person", "Shows no store details. Records the attempt", "Access control"],
       ["Module is down", "A separate check sends an email", "The data engineer on duty"]]) + "<p>Each message follows the same order: what happened, what it means for you, what to do now. Leave out error codes and the names of internal systems.</p>"),
     ("live", "A module cannot report its own death", 2, "<p>If Smart alerts stops, it cannot send an alert to say so. Something outside it must notice. At Lanternworks, the module writes a short \"I am running\" line to Logs every five minutes. When two lines are missing, a separate job sends an email.</p><p>Ask your data engineer: \"If this stopped at 5:40, who would know, and how?\" A common first answer is \"a user would tell us\".</p>"),
     ("self", "Old number or no number?", 2, "<p>When data is late you can show the last value or show nothing. Both can be right. For milk, last night's count with a clear time still helps. For a medicine dose or a payment, an old number could do harm, so the safe answer is to show none and say why.</p><p>Ask what happens if the person acts on the old number and it is wrong. Then write your answer in the failure line, so the next owner knows it was chosen.</p>")],
   story="<strong>Signed in, and still the wrong person.</strong> Amazon's guidance on software that serves many clients (which it marks as a historical reference) describes a trap: \"a user could be authenticated and authorized, and still access the resources of another tenant\". A tenant is one client company. Checking who someone is does not check whose data they see. That is why \"wrong person\" has its own failure line and its own test.")],
 demo=dict(h2="Write your module on one page", lede="Take your charter from session 1 and your handovers from session 5. Draw with a pen. Then sit with a data engineer, or a partner who plays one, and ask them to find what is wrong.",
  fig=fig("a6d", 312, "Three sheets of paper lead to a conversation. Sheet one is the drawing, sheet two is the contract for one input and one output, sheet three is the failure lines. An arrow leads to two people: the data engineer asks what happens at 6:10 if the load is late, and the module owner answers by pointing to the failure lines.", "three sheets, then one person whose job is to find the gap", [
     doc(40, 50, 118, 146, "tint", 0), stack(56, 88, 32, 34), arrow(93, 106, 108, 106), bell(112, 88, "soft", .7), line(56, 150, 142, 150, color=FAINT), line(56, 168, 124, 168, color=FAINT),
     doc(188, 50, 118, 146, "tint", 0), socket(202, 84, "soft", .68), line(204, 146, 290, 146, color=FAINT), line(204, 160, 290, 160, color=FAINT), line(204, 174, 270, 174, color=FAINT),
     doc(336, 50, 118, 146, "tint", 0), bell(350, 84, "white", .7), line(394, 102, 438, 102, color=FAINT), door(352, 134, sc=.6), line(394, 158, 438, 158, color=FAINT),
     label(99, 220, "1 · The drawing", "H", "middle"), label(99, 236, "in, work, out, kept", "S", "middle"),
     label(247, 220, "2 · The contract", "H", "middle"), label(247, 236, "one input, one output", "S", "middle"),
     label(395, 220, "3 · The failures", "H", "middle"), label(395, 236, "what the user sees", "S", "middle"),
     arrow(462, 123, 510, 123),
     speech(530, 34, 170, 76, "The load is late. What does the manager see at 6:10?", fill="mint"), person(530, 134, "mint"), label(552, 220, "Data engineer", "L", "middle"),
     speech(716, 34, 134, 76, "Last night's count, with its time on it.", fill="white"), person(716, 134), label(738, 220, "You", "L", "middle"),
     label(30, 286, "The review has worked when at least one line on your page has been crossed out and corrected.", "N")]),
  steps=[("<strong>Draw the page.</strong> Six minutes. Put your module's edge in the middle. Add at most three things in, three things it does and two things out. Circle every place where something is kept. Follow one real item through it.", "★ Smart alerts, the drawing in words", """
In     Crates fit to sell (Analytics). Who is on shift (Access
       control). Events (Logs).
Does   Checks the rule. Picks the person. Sends one alert.
Out    An alert on a phone. A record of what they did (to Logs).
Kept   Rules and the record: here. Names and roles: not here."""),
   ("<strong>Write the contract for one input.</strong> Five minutes. Choose the input that would hurt most if it were wrong. Fill in six lines, and add how each promise is checked.", "★ Smart alerts, what we take from Analytics", """
Name       crates_fit_to_sell, one row per store
Meaning    Crates not past date and not damaged
Fresh      Ready by 5:30 every day. Checked at 5:35.
Quality    Every open store is present. No count below zero.
Call       Analytics channel. Reply within 15 minutes, 5:00-8:00.
Change     Notice 30 days before a change of meaning. Now 2.1.0."""),
   ("<strong>Write the contract for one output.</strong> Four minutes. Now you are the one who promises. Promise only what you can check.", "★ Smart alerts, what we give to Logs", """
Name       alert_actions, one row per alert
Meaning    What the person marked: ordered, checked, not needed
Fresh      Within 5 minutes of the tap
Quality    Every alert sent has a row, even with no action yet
Call       Smart alerts channel, working hours
Change     New action types are added, never renamed. Now 1.0.0."""),
   ("<strong>Write three failure lines and review them together.</strong> Seven minutes. Use late data, missing data and one more. Your data engineer asks \"and then what?\" until you reach something the user sees.", "★ Smart alerts, three failure lines", """
If the count is late, the alert shows last night's count and its
time, and asks the manager to check the shelf.
If a store is missing, we say "no count today". We do not guess.
If the module is down, an email says so within 15 minutes.""")],
  bad=("A contract that promises nothing you can check", "Data will be high quality and refreshed regularly. Please contact\nthe team in case of any issues.")),
 home_h2="Before session 7", home=["Ask the owner of your input to sign the contract or change it. Keep the version you both accept.", "Check one promise for five working days. Write down the time your input was really ready each day.", "Ask a person who does not code to explain your drawing back to you. Change the part where they stop.", "Ask two clients, or two teams, what they would need to be different in your module. Bring both lists to session 7."],
 quiz=[dict(q="Analytics changes \"fit to sell\" so that it leaves out reserved crates. Column names stay the same. How should the change be treated?", a=3, o=["As a patch, because no column was touched", "As a minor change, because it adds detail", "As no change, because nothing will show an error", "As a major change, with notice before it happens"], why="Everyone who reads the number will now read it wrongly, and nothing warns them. A change of meaning breaks the promise even when the table looks the same."),
  dict(q="The stock count has not arrived by 6:10. Which behaviour serves the shift manager best?", a=1, o=["Send nothing until the new count arrives", "Send last night's count, with its time, and ask them to check the shelf", "Send last night's count as normal, to avoid worry", "Send an error code, so that support can find the cause"], why="The manager can still act if they know how old the number is. Silence looks like good news, an old number with no time on it misleads, and an error code helps only the team."),
  dict(q="To go faster, a developer suggests copying the list of shift managers into Smart alerts. What is the best reply?", a=2, o=["Yes, speed matters most in a first version", "No, modules must never hold any copy of data", "Access control holds the true list. If we copy it, how does the copy stay correct?", "Ask the client to send us the list each month"], why="A copy can be acceptable when it has a date and a way to refresh. The risk is a second list that nobody updates, so an alert reaches someone who has left.")],
 sources=[(1, "Sections of a data contract", "Open Data Contract Standard, Bitol, read at source"), (1, "Major, minor, patch, and warning before removal", "semver.org 2.0.0, read at source. Written for software; using it for data is our extension"), (1, "Signed in and still seeing another client's data", "AWS SaaS Architecture Fundamentals, marked as a historical reference, read at source"), (0, "Smart alerts drawing, contract times and messages", "Constructed for teaching"), (0, "The six-line contract and the failure lines", "Working practice, shorter than the full standard")],
 cheat=[("Four questions", "What comes in, what it does, what goes out, where things are kept."), ("Follow one item", "Explain the page by walking one real alert through it."), ("Six promises", "Name, meaning, freshness, quality, who to call, change."), ("Meaning changed", "That is a major change, even if every column keeps its name."), ("No silence", "Say what happened, what it means, and what to do now."), ("Outside check", "A module that has stopped cannot tell anyone. Something else must.")],
 next="Your page describes one module for one client. Session 7 asks what happens when twelve clients want it to be different, and which parts of your page may change.")
