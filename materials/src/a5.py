from pagelib import *
LX = [160 + 118 * i for i in range(6)]
LY = [36, 98, 160, 222, 284]


def stop(col, lane, head, text, **k):
    return box(LX[col], LY[lane] + 8, 100, 46, head, [text], **k)


PAGE = dict(
 level=2, accent="across modules", aud=["Module owners with stories written", "Analysts who know one user group well"],
 agenda=["One morning, five modules", "your journey map"],
 desc="Follow one person through one goal, mark every point where one module hands over to another, and choose the one moment to fix.",
 sub="Each module can work well and the person using them can still have a bad morning. They do not see modules. They see one problem and a clock. A journey map follows that person from start to finish and shows where they wait, sign in again, or stop trusting a number. You leave with a map of one journey, with a name on every handover.",
 intro_h2="Where this session sits",
 intro="Session 4 gave you stories for your own module. This session follows the person when they leave it. The example is Smart alerts at <strong>Lanternworks, a constructed software company</strong> whose platform has twelve modules. We follow a shift manager at the Grocer, one of its clients, through one early morning. The morning and its times are constructed. To learn how to interview and observe people well, see <a href=\"https://phoebefu6.github.io/learn-product-design-with-phoebe/\">Product Design</a>.",
 win="A journey map for one person and one goal: the steps, the time each one takes, how it feels, and every handover between modules marked with an owner. One moment is circled as the one to fix first, with a reason.",
 parts=[
  dict(covers="one person, one goal, one real day", h2="Follow one person, not all users", mins=5,
   lede="Nielsen Norman Group describes a journey map as \"a visualization of the process that a person goes through in order to accomplish a goal\". Two words matter most: a person, and a goal. Choose one of each, and use a day that really happened.",
   fig=fig("a5a", 372, "Five moments in a shift manager's morning. 6:10, a bell: the alert says milk is low. 6:12, a phone and a closed door: asked to sign in again. 6:20, two screens showing 12 and 31 crates. 6:45, the manager has counted the crates by hand. 6:57, the order is placed, three minutes before the depot closes orders at 7:00. A line below shows the mood falling until the two numbers disagree, then rising when the order is placed.", "the order was placed in time, and 45 of the 47 minutes went on getting past the product", [
     person(56, 42), bell(114, 48, "soft"),
     phone(222, 26, 56, 92), door(296, 36),
     screen(362, 40, 72, 70), label(398, 90, "12", "V", "middle"), screen(446, 40, 72, 70), label(482, 90, "31", "V", "middle"),
     person(540, 42), brick(598, 80, 34, 26), brick(638, 80, 34, 26), brick(618, 48, 34, 26),
     person(708, 42, "mint"), doc(766, 34, 56, 74, "mint", 3),
     label(110, 142, "6:10", "H", "middle"), label(110, 160, "alert: milk is low", "S", "middle"),
     label(275, 142, "6:12", "H", "middle"), label(275, 160, "asked to sign in again", "S", "middle"),
     label(440, 142, "6:20", "H", "middle"), label(440, 160, "two different numbers", "S", "middle"),
     label(605, 142, "6:45", "H", "middle"), label(605, 160, "has counted by hand", "S", "middle"),
     label(770, 142, "6:57", "B", "middle"), label(770, 160, "order placed", "S", "middle"),
     path("M110 228 C170 232 220 252 275 264 C330 276 380 298 440 298 C500 298 550 288 605 274 C670 256 710 226 770 218"),
     dot(110, 228), dot(275, 264), dot(440, 298, fill="red"), dot(605, 274), dot(770, 218, fill="mint"),
     label(110, 212, "ready to act", "A", "middle"), label(286, 252, "annoyed", "A"), label(440, 323, "does not trust either one", "R", "middle"), label(616, 296, "tired, but sure", "A"), label(770, 202, "relieved", "A", "middle"),
     label(30, 354, "Constructed morning. The goal: order milk before the depot closes orders at 7:00.", "N")]),
   cards=[("live", "The five parts of a journey map", 3, "<p>The Nielsen Norman Group guide lists five parts. Here is each one for this morning.</p>" + table(["Part", "What it means", "This morning"], [
       ["Actor", "The one person we follow", "A shift manager who opens the store"],
       ["Scenario and expectations", "The situation, and what they hope for", "Milk is low. They expect to order in a few minutes"],
       ["Phases", "The big steps in order", "Hear, check, decide, act"],
       ["Actions, mindsets and emotions", "What they do, think and feel at each step", "Counts crates, thinks \"which number is right?\", feels annoyed"],
       ["Opportunities", "What we could make better", "One number, one sign-in, a clear next step"]]) ),
     ("live", "Why one real day is enough to start", 2, "<p>\"A typical user\" has no clock and never gets annoyed. A real person on a real day has both. Ask them to open their phone and walk you through the last time it happened. Write down times, the screens they opened, and the places where they left your product to call someone.</p><p>One day is a start and not proof. Check the map with two or three more people before you spend build time on it.</p>"),
     ("self", "Fact, quote or guess", 2, "<p>A map drawn in a meeting room shows how the team hopes the product is used. Mark every item on yours with one letter: <strong>F</strong> for something in the logs, <strong>Q</strong> for something a user said, and <strong>G</strong> for a guess. Guesses are allowed. They are your next interview questions.</p><p>Your notes from <a href=\"a3-users-and-evidence.html\">session 3</a> should supply most of the Fs and Qs.</p>")],
   story="<strong>The action that nobody counted.</strong> At constructed Lanternworks, the shift manager placed the milk order by 6:57. The alert still counted as \"not acted on\", because they ordered in the depot's own form and never went back to the alert. The log showed a failure. The person had a success. Following the person showed the team that their one number was missing real actions."),
  dict(covers="where one module hands to another", h2="Trouble sits at the handovers", mins=5,
   lede="A handover is the point where one module stops and another begins. Each side has an owner who can say \"my part works\". The gap between them often has no owner, so nobody sees what happens there.",
   fig=fig("a5b", 392, "Five lanes, one per module: Pipelines, Analytics, Smart alerts, BI, Access control. A path crosses them from left to right. Pipelines loads the stock at 5:00, Analytics counts crates at 5:30, Smart alerts sends the alert at 6:10, Access control asks for sign-in at 6:12, BI shows the dashboard at 6:20, and the path should return to Smart alerts to mark it done. Five handovers are numbered. Handover 3 costs 8 minutes, handover 4 shows a different number and costs 25 minutes, and handover 5 never happens.", "five modules, five handovers, and the trouble starts when the person leaves the alert", [
     label(30, 22, "MODULE", "A"), label(160, 22, "THE SAME MORNING, LEFT TO RIGHT", "A"),
     bar(30, LY[2] + 2, 820, 58, "mint50")] + [line(30, y, 850, y, color=FAINT) for y in LY[:2] + LY[4:] + [346]] +
     [label(40, y + 36, n, "L") for y, n in zip(LY, ["Pipelines", "Analytics", "Smart alerts", "BI", "Access control"])] + [
     stop(0, 0, "5:00", "stock loaded"), stop(1, 1, "5:30", "crates count"), stop(2, 2, "6:10", "alert sent", fill="mint"), stop(3, 4, "6:12", "sign in"), stop(4, 3, "6:20", "dashboard"), box(756, LY[2] + 8, 86, 46, "Mark it", ["as done"], dash=True),
     path("M264 67 L316 67"), arrow(328, 79, 328, 102), dot(328, 67, 11), label(328, 71, "1", "W", "middle"),
     path("M382 129 L434 129"), arrow(446, 141, 446, 164), dot(446, 129, 11), label(446, 133, "2", "W", "middle"),
     path("M500 191 L552 191"), arrow(564, 203, 564, 288), dot(564, 191, 11, "red"), label(564, 195, "3", "R", "middle"),
     path("M618 315 L670 315"), arrow(682, 303, 682, 280), dot(682, 315, 11, "red"), label(682, 319, "4", "R", "middle"),
     path("M736 253 L788 253", dash=True), arrow(800, 241, 800, 218, dash=True), dot(800, 253, 11, "red"), label(800, 257, "5", "R", "middle"),
     label(548, 250, "asked to sign in again: 8 minutes", "R", "end"), label(702, 319, "another number: 25 min", "R"), label(800, 277, "never happens", "R", "middle"),
     label(30, 374, "Handovers 1 and 2 are invisible to the person until the data is late. Then they feel those too.", "N")]),
   cards=[("live", "Four kinds of trouble at a handover", 3, table(["What goes wrong", "What the person says", "This morning"], [
       ["They must prove who they are again", "\"I was already signed in\"", "The alert opens a dashboard that asks for sign-in"],
       ["The same thing has two values", "\"Which one is right?\"", "The alert says 12 crates, the dashboard says 31"],
       ["Their place is lost", "\"Now where was I?\"", "The dashboard opens on all stores, not on this one"],
       ["There is no way back", "\"I did it. Who knows?\"", "Nothing returns them to the alert to mark it done"]]) + "<p>Walk through your own product with this table. Most owners find at least one example in ten minutes, because they only ever test their own side.</p>"),
     ("live", "Both numbers were correct", 2, "<p>The alert counted crates <strong>fit to sell</strong>: 12. The dashboard counted <strong>all crates in the building</strong>, including those past their date: 31. Each module had passed its own checks. Both screens used the same label, \"Milk in stock\".</p><p>As an analyst you have seen this many times. What changes now is your question. You used to ask which query is right. You now ask who must agree on one meaning, and you bring those two people together.</p>"),
     ("self", "Handovers to people count too", 2, "<p>Sometimes the next step is not a module. The shift manager phones the stock room, or sends a photo to a colleague. Draw these in a lane called \"Outside the product\". They often show what the product does not yet do. They are also easy to miss, because no log records them.</p>")],
   story="<strong>Five owners in one room.</strong> At constructed Lanternworks, the module owner put this map on a wall and asked each of the five owners to stand by their lane. All five said their part worked, and all five were right. Then they were asked who owned the space between lanes 3 and 5. Nobody answered. The meeting ended with a name on each handover, and that was its most useful result."),
  dict(covers="how bad, how often, whose module", h2="Choose one moment to fix", mins=5,
   lede="A good map shows more problems than you can fix. Ask three questions about each one: how bad is it when it happens, how often does it happen, and whose module must change? The first two tell you what matters. The third tells you who must be in the room.",
   fig=fig("a5c", 358, "A chart of four moments over 20 mornings. Across is how many mornings it happened, up is minutes lost each time. Late data: 2 mornings, 40 minutes. Two numbers disagree: 9 mornings, 25 minutes. No next step in the alert: 14 mornings, 12 minutes. Sign in again: 18 mornings, 8 minutes. Circle size shows total minutes: 80, 225, 168 and 144. The two numbers moment is largest. On the right, the BI owner and the Analytics owner stand on each side of one shared definition.", "neither the worst moment nor the most frequent one costs the most time", [
     label(30, 24, "MINUTES LOST EACH TIME", "A"), path("M80 40 L80 280 L560 280"),
     label(70, 76, "40", "S", "end"), label(70, 180, "20", "S", "end"), label(70, 284, "0", "S", "end"),
     label(80, 300, "0", "S", "middle"), label(285, 300, "10", "S", "middle"), label(490, 300, "20", "S", "middle"), label(560, 300, "mornings", "S", "end"),
     dot(121, 72, 9, "soft"), label(140, 70, "Late data"), label(140, 85, "Pipelines · 80 minutes in all", "S"),
     dot(264, 150, 16, "mint"), label(290, 147, "Two numbers disagree", "B"), label(290, 162, "BI and Analytics · 225 in all", "S"),
     dot(367, 218, 13, "soft"), label(346, 221, "No next step", "L", "end"), label(346, 236, "Smart alerts · 168 in all", "S", "end"),
     dot(449, 238, 12, "soft"), label(470, 235, "Sign in again"), label(470, 250, "Access · 144 in all", "S"),
     label(720, 24, "WHO MUST BE IN THE ROOM", "A", "middle"),
     person(606, 66), doc(684, 56, 72, 90, "mint"), person(790, 66), path("M654 100 L678 100"), path("M762 100 L786 100"),
     label(628, 154, "BI owner", "L", "middle"), label(812, 154, "Analytics", "L", "middle"), label(720, 174, "one meaning of \"in stock\"", "B", "middle"),
     box(590, 196, 260, 84, "The fix you can ask for", ["Both screens use the Analytics count of crates fit to sell, and say so on the label."], fill="tint"),
     label(30, 338, "Constructed notes from 20 mornings. Larger circle = more minutes lost in total.", "N")]),
   cards=[("live", "Do the simple sum, then look again", 3, "<p>Multiply the minutes lost by the number of times. This gives an order to start from.</p>" + table(["Moment", "Minutes", "Mornings of 20", "Total", "Who must change"], [
       ["Two numbers disagree", "25", "9", "225", "BI and Analytics"],
       ["No next step in the alert", "12", "14", "168", "Smart alerts"],
       ["Sign in again", "8", "18", "144", "Access control and BI"],
       ["Late data", "40", "2", "80", "Pipelines"]]) + "<p>Then ask what the sum leaves out. A wrong number also costs trust: a person who has been misled once may check every alert by hand. Late data on a busy day could mean empty shelves. Write that beside the total, so people can argue with your reasons.</p>"),
     ("live", "When the fix is in someone else's module", 2, "<p>\"No next step\" is inside Smart alerts, so you can start on Monday. It was already the top idea in <a href=\"a2-the-module-idea-pool.html\">session 2</a>. \"Two numbers\" needs two other owners. You cannot order that work, and you can make it easy to say yes.</p><p>Bring three things: the map, the total, and one small request. \"Could the dashboard use the fit-to-sell count?\" is small. \"Please align your metrics\" gives nobody a first step.</p>"),
     ("self", "What to do about the moments you leave", 2, "<p>Keep them on the map with the date and the total. Say openly that they wait, and why. If the number of mornings changes, the order changes too.</p><p>Four moments and 20 mornings from one person is a small sample. Before a large build, ask the logs whether other stores show the same pattern. The wider view, across many clients and all twelve modules, belongs to the product owner in <a href=\"b4-behaviour-across-modules.html\">behaviour across modules</a>.</p>")],
   story="<strong>Start from what people care about.</strong> Google's site reliability book gives this advice about choosing targets: \"Start by thinking about (or finding out!) what your users care about, not what you can measure\". The handover is a good example. Each module at Lanternworks measured its own speed, and all the charts were green. No chart measured the 45 minutes, because they were spread across several modules.")],
 demo=dict(h2="Map one journey through your module", lede="Use your own module and one real person from your session 3 notes. If you have no real person yet, use your own last bad morning with a data product. Draw by hand: a map that looks unfinished gets more honest comments.",
  fig=fig("a5d", 326, "How your map is put together. One person on the left follows an arrow through four steps: hear, check, decide, act. In each gap between steps sits a handover circle, and under each circle stands an owner. The middle handover is highlighted as the one moment to fix.", "steps on top, handovers in the gaps, and an owner standing under each one", [
     person(40, 58, "soft"), label(62, 146, "one person", "L", "middle"), label(62, 162, "one goal", "S", "middle"),
     box(140, 62, 130, 66, "1 · Hear", ["time and module"], fill="tint"), box(333, 62, 130, 66, "2 · Check", ["time and module"], fill="tint"), box(526, 62, 130, 66, "3 · Decide", ["time and module"], fill="tint"), box(719, 62, 131, 66, "4 · Act", ["time and module"], fill="tint"),
     arrow(92, 95, 135, 95)] + [i for k, x in enumerate((301, 494, 687)) for i in (
       path(f"M{x-27} 95 L{x-14} 95"), dot(x, 95, 11, "mint" if k == 1 else "white"), arrow(x + 14, 95, x + 28, 95), arrow(x, 110, x, 176, dash=True), person(x - 22, 182, "mint" if k == 1 else "white"))] + [
     label(301, 268, "owner: a name", "S", "middle"), label(494, 268, "the moment to fix", "B", "middle"), label(687, 268, "owner: a name", "S", "middle"),
     label(301, 46, "handover", "A", "middle"), label(494, 46, "handover", "A", "middle"), label(687, 46, "handover", "A", "middle"),
     label(30, 306, "If two steps sit in the same module, there is no handover between them. Leave that gap empty.", "N")]),
  steps=[("<strong>Choose the person, the goal and the day.</strong> Four minutes. The goal is theirs, so it should not mention your module.", "★ Smart alerts, the top of the map", """
Person     Shift manager at the Grocer, opens the store alone.
Goal       Order milk before the depot closes orders at 7:00.
Day        Last Tuesday. They showed us on their phone.
Expected   "Two taps and it is done.\""""),
   ("<strong>Draw the steps.</strong> Seven minutes. Give each step a time, the module it happens in, and one word for the feeling. Mark each line F for fact, Q for quote or G for guess.", "★ Smart alerts, the steps", """
6:10  Smart alerts     Alert: milk is low, 12 crates    ready      F
6:12  Access control   Asked to sign in again           annoyed    F
6:20  BI               Dashboard says 31 crates         no trust   Q
6:45  Outside          Has counted the crates by hand   tired      Q
6:57  Outside          Order placed in the depot form   relieved   Q"""),
   ("<strong>Mark the handovers and name an owner.</strong> Five minutes. Draw a line wherever the module changes. Put one name on each line. Write \"nobody\" if that is true, because that is a finding.", "★ Smart alerts, the handovers", """
Smart alerts to Access control   signs in again        nobody yet
Access control to BI             another number        BI owner, with Analytics
BI back to Smart alerts          never marked as done  me"""),
   ("<strong>Choose one moment and test it on a partner.</strong> Six minutes. Multiply how bad by how often. Your partner asks one question: \"What would the person notice on the first morning after the fix?\"", "★ Smart alerts, the moment to fix", """
Moment     Alert and dashboard show different numbers.
How bad    25 minutes, and they stop trusting the alert.
How often  9 of 20 mornings. Total 225 minutes.
Whose      BI and Analytics. I bring the map and the request.
Notice     The same number on both screens, with the same label.""")],
  bad=("A map with no person, no clock and no trouble", "User receives alert > User views dashboard > User takes action\nAll modules working as designed.")),
 home_h2="Before session 6", home=["Show your map to the person it describes. Ask: \"What did I get wrong?\" Correct it while they watch.", "Do the journey yourself on a phone, signed out, at the hour when they do it. Write down every time you wait.", "Take one handover marked \"nobody\" to the two owners beside it. Agree on one name.", "For your chosen moment, list what your module takes in and what it hands over. You will need both lists in session 6."],
 quiz=[dict(q="You want to map how people use your module. Which starting point is best?", a=1, o=["All client users during an average week", "One shift manager ordering milk last Tuesday", "Every screen in the module, in menu order", "The three client groups with the most sign-ins"], why="A journey needs one person, one goal and a real day. Averages hide the waiting, and a list of screens shows your product instead of their morning."),
  dict(q="The alert says 12 crates and the dashboard says 31. Both modules pass their own tests. What is the best next move?", a=2, o=["Ask each team to run its tests again", "Remove the dashboard link from the alert", "Bring both owners together to agree on one meaning and label", "Add a help page that explains the difference"], why="Each side is correct by its own definition, so more testing finds nothing. The missing thing is an agreement between two owners. Removing the link hides the problem, and the person at 6:20 will not read a help page."),
  dict(q="Moment X loses 40 minutes but happened on 2 of 20 mornings. Moment Y loses 12 minutes and happened on 14. What do you do first?", a=0, o=["Start with Y, and write down what a bad X day could cost", "Start with X, because 40 minutes is the worst case", "Fix both at once, so that nobody is disappointed", "Wait until you have a full year of data"], why="Y costs 168 minutes and X costs 80. The sum sets the starting order. The note beside X matters, because minutes alone do not show the cost of an empty shelf.")],
 sources=[(1, "Definition and five parts of a journey map", "Wang and Gibbons, Nielsen Norman Group, Journey Mapping 101, read at source"), (1, "Start from what users care about", "Google SRE book, chapter 4, 2017, read at source"), (0, "The Grocer's morning, its times and the 20 mornings", "Constructed for teaching"), (0, "Minutes multiplied by mornings as a first order", "Working practice. It leaves out trust and rare but serious harm")],
 cheat=[("One of each", "One person, one goal, one day that really happened."), ("Five parts", "Actor, scenario and expectations, phases, actions and feelings, opportunities."), ("Fact, quote, guess", "Mark every line. Guesses become interview questions."), ("Handover", "Where one module stops and the next begins. Each one needs a name."), ("Two right numbers", "Agree on one meaning, then on one label."), ("One moment", "How bad, how often, whose module. Then one small request.")],
 next="Your map shows where your module meets its neighbours. Session 6 draws the module itself on one page, and turns each handover into a written promise that both sides can check.")
