from pagelib import *


def btn(x, y, w, t, fill="mint"):
    return box(x, y, w, 30, t, fill=fill, center=True, rx=8)


def pale(x, y, t, color):
    return "", f'<text x="{x}" y="{y}" style="font: 600 12px Inter, sans-serif; fill: {color}">{t}</text>\n        '


GX, GY = [30, 312, 594], [40, 202]
PAGE = dict(
 level=3, accent="that work", aud=["Module owners with a fit table", "Analysts who will brief a designer"],
 agenda=["One job, five states, two roles", "three screens and a test"],
 desc="Sketch three screens with one job each, draw the states people forget, and test them with one person for five minutes.",
 sub="A drawing of a screen is the cheapest way to find out that two people imagined different things. You are not replacing a designer. You are deciding what each screen is for, what it says when there is nothing to show, and who may change what. You leave with three connected screens that someone else has already tried to use.",
 intro_h2="Where this session sits",
 intro="Session 7 sorted your clients' needs into fixed, setting, add-on and decline. Every setting now needs a place on a screen and a starting value. The example is Smart alerts at <strong>Lanternworks, a constructed software company</strong>; the screens and the test are constructed too. Visual craft, such as type, colour and spacing, belongs to <a href=\"https://phoebefu6.github.io/learn-product-design-with-phoebe/\">Product Design</a>. Dashboards have their own home in <a href=\"https://phoebefu6.github.io/learn-dashboard-design-with-phoebe/\">Dashboard Design</a>.",
 win="A three-screen prototype you can click or turn over by hand. Each screen has one job, one of them has four extra states, and one person has tried to use it while you watched. Paper, slides or any design tool will do.",
 parts=[
  dict(covers="one job per screen", h2="Three screens, three jobs", mins=5,
   lede="A screen works when a person can say what it is for. Write that job as one short sentence before you draw anything. If the sentence needs \"and\", you may have two screens.",
   fig=fig("a8a", 400, "Three drawn screens for Smart alerts. A phone shows one alert: milk is low, 12 crates fit to sell at 5:30, with one green button, order now, and a quieter one, not needed. A browser window shows the alert list: milk is open, cold room is assigned, bread is done, with a green button, open the first. A second window shows the rule set-up: when milk falls 40 percent below usual, tell the shift manager in team chat, with a green button, save the rule. The shift manager uses the first two, the regional manager the third.", "each screen has one job and one main button", [
     label(30, 26, "1 · THE ALERT", "A"), label(222, 26, "2 · THE ALERT LIST", "A"), label(550, 26, "3 · THE RULE SET-UP", "A"),
     phone(30, 40, 160, 244), bell(46, 54, "soft", .6), label(84, 76, "Milk is low", "H"), label(46, 112, "12 crates fit to sell", "I"), label(46, 129, "counted at 5:30", "S"), label(46, 156, "Order before 7:00", "L"), btn(46, 174, 128, "Order now"), btn(46, 214, 128, "Not needed", "white"),
     screen(222, 40, 296, 244), label(238, 80, "Today, 3 alerts", "H"), line(238, 92, 502, 92, color=FAINT),
     dot(246, 115, 6, "pri"), label(262, 119, "Milk is low"), label(502, 119, "open", "A", "end"), line(238, 134, 502, 134, color=FAINT),
     dot(246, 157, 6, "soft"), label(262, 161, "Cold room is warm"), label(502, 161, "with a colleague", "S", "end"), line(238, 176, 502, 176, color=FAINT),
     dot(246, 199, 6, "white"), label(262, 203, "Bread is low"), label(502, 203, "done 6:20", "S", "end"), line(238, 218, 502, 218, color=FAINT), btn(350, 236, 152, "Open the first"),
     screen(550, 40, 300, 244), label(566, 80, "Milk rule", "H"),
     label(566, 115, "Falls below usual by", "S"), box(720, 97, 114, 28, "40%", hc="L", rx=6), label(566, 157, "Tell", "S"), box(720, 139, 114, 28, "shift manager", hc="L", rx=6), label(566, 199, "Where", "S"), box(720, 181, 114, 28, "team chat", hc="L", rx=6), btn(700, 236, 134, "Save the rule"),
     person(88, 300, "soft", .8), label(134, 322, "Shift manager", "L"), label(134, 338, "\"What do I do now?\"", "S"),
     person(284, 300, "soft", .8), label(330, 322, "Shift manager", "L"), label(330, 338, "\"What is still open?\"", "S"),
     person(614, 300, "white", .8), label(660, 322, "Regional manager", "L"), label(660, 338, "\"When should we hear?\"", "S"),
     label(30, 386, "Constructed screens. The green button is the one thing each screen wants to happen.", "N")]),
   cards=[("live", "Write the job, then cut what does not serve it", 3, table(["Screen", "Its one job", "What we left out, and why"], [
       ["The alert", "Help one person take the next step", "A chart of the week. It is 6:10 and they are standing up"],
       ["The alert list", "Show what still needs someone", "Counts by month. That belongs in a report"],
       ["The rule set-up", "Let a regional manager change when we speak", "The data source. That is chosen once, with the engineer"]]) + "<p>Everything you leave out needs a home or an honest \"no\". Keep the list. Someone will ask.</p>"),
     ("live", "The button says what will happen", 2, "<p>\"Submit\" and \"OK\" describe the computer. \"Order now\" and \"Save the rule\" describe the person's next step. Read only the buttons on your screen. You should still be able to tell what the screen is for.</p><p>Use your users' words. Shift managers say \"crates\", so the screen says crates and not \"units\". Use the same word on all three screens.</p><p>\"Order now\" opens the depot's own form. Placing the order stays outside the module, as the charter in session 1 says.</p>"),
     ("self", "Draw rough on purpose", 2, "<p>A neat picture invites comments about colour. A rough one invites comments about the idea. Start with a pen. If you want something clickable, put each screen on its own slide and link the buttons to the next slide.</p><p>Give a designer your three jobs, your states and your test notes. They need those more than your layout.</p>")],
   story="<strong>Six buttons at six in the morning.</strong> In the first version at constructed Lanternworks, the alert had six buttons, including \"Share\", \"Export\" and \"View trend\". People opened 1,302 alerts in 30 days and acted on 378. In five interviews, three people said they did not know what to do next. The new alert has two buttons. The team keeps a list of what was removed, in case someone needs it."),
  dict(covers="the states people forget", h2="The same screen on a bad day", mins=5,
   lede="A state is a version of a screen that depends on what is happening. Most sketches show a full screen on a good day. New clients see the empty one first, and worried people see the error.",
   fig=fig("a8b", 382, "The alert list drawn six times. A normal day: three alerts. Empty: a bell and the words no alerts since 5:00, last check 6:05. Loading: grey bars and the words getting today's alerts. Error: we cannot load the list, with a button to try again. No permission: a closed door and ask your manager for access. Too much: 140 alerts, with the 5 most urgent shown first.", "one screen, six mornings, and each one still tells the person what to do", [
     label(GX[0], 28, "A NORMAL DAY", "H"), screen(GX[0], GY[0], 256, 120), *[i for k, n in enumerate(["Milk is low", "Cold room is warm", "Bread is low"]) for i in (dot(50, 80 + 28 * k, 5, "pri" if k == 0 else "white"), label(64, 84 + 28 * k, n))],
     label(GX[1], 28, "EMPTY", "H"), screen(GX[1], GY[0], 256, 120, "mint50"), bell(328, 78, "white"), label(392, 90, "No alerts since 5:00", "L"), label(392, 108, "Last check at 6:05.", "I"), label(392, 125, "The module is running.", "I"),
     label(GX[2], 28, "LOADING", "H"), screen(GX[2], GY[0], 256, 120, "mint50"), bar(610, 72, 190, 14), bar(610, 96, 150, 14), label(610, 138, "Getting today's alerts", "I"),
     label(GX[0], 190, "ERROR", "H"), screen(GX[0], GY[1], 256, 128, "mint50"), label(46, 244, "We cannot load the list", "L"), label(46, 262, "Your alerts are safe. Try again,", "I"), label(46, 278, "or use the stock list.", "I"), btn(46, 286, 100, "Try again", "white"),
     label(GX[1], 190, "NO PERMISSION", "H"), screen(GX[1], GY[1], 256, 128, "mint50"), door(330, 232, sc=.95), label(400, 252, "This is another store", "L"), label(400, 270, "Your manager can", "I"), label(400, 286, "give you access.", "I"),
     label(GX[2], 190, "TOO MUCH", "H"), screen(GX[2], GY[1], 256, 128, "mint50"), *[path(f"M{766+5*k} {262+8*k} L{766+5*k} {236+8*k} L{818+5*k} {236+8*k}") for k in range(4)], bar(786, 268, 56, 30, "soft"), label(610, 252, "140 alerts today", "L"), label(610, 270, "Here are the 5 that", "I"), label(610, 286, "cannot wait.", "I"), 
     label(30, 356, "Constructed screens. Each one says what is happening, then what the person can do.", "N")]),
   cards=[("live", "What each state must say", 3, table(["State", "The person wonders", "The screen answers"], [
       ["Empty", "\"Is it broken, or is all well?\"", "Nothing is wrong, when we last checked, what appears here later"],
       ["Loading", "\"Did my tap work?\"", "Yes, and what is on its way"],
       ["Error", "\"Did I do something wrong?\"", "What failed, what is safe, what to try"],
       ["No permission", "\"Why can I not see this?\"", "Whose it is, and who can give access"],
       ["Too much", "\"Where do I start?\"", "The few that matter, and a way to the rest"]]) + "<p>Nielsen's first guideline for screens says: \"The design should always keep users informed about what is going on\". Each of the five states is one case of that sentence.</p>"),
     ("live", "Empty has more than one meaning", 2, "<p>\"No alerts\" on the first day means that no rules exist yet. The screen should offer \"Set your first rule\". \"No alerts\" on a quiet morning is good news. The screen should say when it last checked. \"No alerts\" after the module stopped is a failure, and it must not look like good news.</p><p>These are three different screens. Your failure lines from <a href=\"a6-the-module-on-one-page.html\">session 6</a> already hold the words for the third.</p>"),
     ("self", "Ask the data for your states", 2, "<p>You have an advantage here. You can count. How many clients have no rules yet? What is the largest number of alerts one store received in a day? How long does the list take to load on a slow morning?</p><p>Draw the screen for the largest real number and for zero. A list that looks tidy with three rows may be impossible to use with 140.</p>")],
   story="<strong>An empty screen is a chance to help.</strong> Nielsen Norman Group published advice on this in September 2021. It is direct: \"Do not default to totally empty states.\" The article asks an empty screen to do three jobs: tell people the status of the system, help them learn what belongs there, and give them a direct way to start. An empty alert list can do all three in two lines and one button."),
  dict(covers="roles, settings, plain words and testing", h2="Who sees what, and can they use it?", mins=5,
   lede="In session 7 you made some needs a setting. A setting without a screen is a support request. Give each one a home, a starting value and a person who may change it. Then check that people can read the screen and use it.",
   fig=fig("a8c", 376, "The same milk rule seen by two roles. The shift manager sees the rule as plain text with a note that the regional manager can change it. The regional manager sees a dial and three values they can change: 40 percent below usual, tell the manager, in chat. On the right, the same sentence printed in two text colours on white: dark text at 16.4 to 1 passes, pale text at 1.5 to 1 fails the 4.5 to 1 minimum.", "the same rule, read by one role and changed by the other, in words both can read", [
     label(30, 26, "SHIFT MANAGER READS", "A"), person(30, 42, "soft", .9), screen(30, 116, 240, 176), label(46, 158, "Milk rule", "H"), label(46, 184, "We tell you when milk is", "I"), label(46, 201, "40% below usual.", "I"), label(46, 236, "Want to change this?", "L"), label(46, 254, "Ask your regional manager.", "I"),
     label(302, 26, "REGIONAL MANAGER CHANGES", "A"), person(302, 42, "mint", .9), screen(302, 116, 262, 176, "mint50"), label(318, 158, "Milk rule", "H"), dial(318, 182, "mint", 1.0),
     label(404, 190, "Below usual", "S"), box(472, 172, 80, 28, "40%", hc="L", rx=6), label(404, 226, "Tell", "S"), box(472, 208, 80, 28, "manager", hc="L", rx=6), label(404, 262, "Where", "S"), box(472, 244, 80, 28, "chat", hc="L", rx=6),
     label(596, 26, "CAN EVERYONE READ IT?", "A"), box(596, 42, 254, 112, "", fill="white"), label(612, 74, "Check the shelf first"), label(612, 104, "16.4 to 1", "V"), label(612, 134, "passes: above 4.5 to 1", "S"),
     box(596, 180, 254, 112, "", fill="white", stroke="#991B1B"), pale(612, 212, "Check the shelf first", "#CDD0E3"), label(612, 242, "1.5 to 1", "V"), label(612, 272, "fails: hard to read in a store", "R"),
     label(30, 332, "Contrast is how different the text is from what is behind it. The two ratios are calculated from these colours.", "N"), label(30, 354, "Screens and rule are constructed. The Grocer changed the first value: the default is a fixed limit.", "N")]),
   cards=[("live", "Every setting needs a home and a default", 3, "<p>A default is the value a client has before they change anything. Many will never change it, so choose it with care.</p>" + table(["Setting from session 7", "Home", "Default", "Who may change it"], [
       ["What counts as unusual", "The rule set-up", "A fixed limit", "Regional manager"],
       ["Where alerts go", "The rule set-up", "Team chat", "Regional manager"],
       ["Sign-off before going live", "Module settings", "One approver", "The client's administrator"],
       ["Where data must stay", "Asked at the start", "None: the client must choose", "The client's administrator, with us"]]) + "<p>The last row has no default on purpose. Guessing where a client's data may be stored could break a rule they must follow. Language and roles are fixed, so they need no screen.</p>"),
     ("live", "Test by watching, not by explaining", 2, "<p>Give one person a task: \"It is 6:10. Show me what you would do.\" Then stay quiet. When they ask \"do I press this?\", answer \"what would you expect?\" Every time you want to explain, write it down. That is where the screen failed.</p><p>How many people? In 2000 Jakob Nielsen advised: \"The best results come from testing no more than 5 users and running as many small tests as you can afford\". His numbers rest on an average, so five is a habit and not a law. Shift managers and regional managers do different jobs, so test some of each.</p>"),
     ("self", "Contrast and plain words", 2, "<p>The web accessibility guidelines (WCAG 2.2, from W3C) ask for a contrast of at least 4.5:1 for normal text and 3:1 for large text. A free contrast checker gives you the ratio from two colour codes. Do not use colour as the only signal either. A red dot means little to someone who cannot see red, so write \"open\" beside it.</p><p>For words, read each line aloud. If you would not say it to a colleague in the store, rewrite it.</p>")],
   story="<strong>Five quiet minutes.</strong> At constructed Lanternworks, a tester looked at the alert sketch and tapped the number 12 instead of \"Order now\". They wanted to see where it came from. The module owner almost explained, and wrote a note instead. Two more people tapped the same number. The next sketch added one line under it: \"counted at 5:30\". Nobody tapped it after that.")],
 demo=dict(h2="Sketch, link and test three screens", lede="Use three sheets of paper, three slides or any design tool. Keep it rough. The last six minutes belong to your partner, so stop drawing when the time comes.",
  fig=fig("a8d", 322, "A five-minute test. On the left, three paper screens are joined by arrows from button to screen. In the middle, your partner holds the first one and says I would tap order now. On the right, you sit with a notepad and do not speak. Your notes hold three lines: what they tapped, where they stopped, what they said.", "your partner talks, you write, and the sketch answers for itself", [
     label(30, 26, "YOUR THREE SCREENS", "A"), phone(30, 52, 72, 124), bar(42, 72, 44, 10), bar(42, 90, 34, 10), bar(42, 130, 48, 18, "mint"), arrow(106, 139, 134, 139),
     screen(140, 64, 112, 100), bar(152, 94, 78, 10), bar(152, 112, 64, 10), bar(196, 136, 44, 16, "mint"), arrow(256, 144, 284, 144), screen(290, 64, 112, 100), bar(302, 94, 40, 10), bar(356, 94, 34, 10), bar(302, 112, 40, 10), bar(356, 112, 34, 10), bar(346, 136, 44, 16, "mint"),
     label(66, 200, "alert", "S", "middle"), label(196, 200, "list", "S", "middle"), label(346, 200, "rule set-up", "S", "middle"), label(30, 232, "Each green button leads to the next sheet.", "N"),
     line(430, 30, 430, 250, dash=True, color=FAINT),
     label(456, 26, "YOUR PARTNER TALKS", "A"), speech(456, 44, 176, 62, "It is 6:10. I would tap \"Order now\".", fill="mint"), person(462, 128, "mint", 1.3), phone(532, 136, 42, 74),
     line(656, 30, 656, 250, dash=True, color=FAINT),
     label(682, 26, "YOU WRITE, SILENTLY", "A"), person(682, 128, "white", 1.3), doc(752, 124, 72, 90, "white", 4),
     label(682, 60, "What they tapped", "L"), label(682, 80, "Where they stopped", "L"), label(682, 100, "What they said", "L"),
     label(30, 290, "If you explain the screen, the test is over. The shift manager will not have you beside them.", "N")]),
  steps=[("<strong>Write three jobs and sketch three screens.</strong> Seven minutes. One sentence, one main button and no more than five things on each screen.", "★ Smart alerts, three jobs", """
Alert         Help one person take the next step.
              Main button: Order now
Alert list    Show what still needs someone.
              Main button: Open the first
Rule set-up   Let a regional manager change when we speak.
              Main button: Save the rule"""),
   ("<strong>Choose one screen and add four states.</strong> Six minutes. Take the screen people open most. Write the words before you draw the shapes.", "★ The alert list, four states", """
Empty           No alerts since 5:00. Last check at 6:05.
Loading         Getting today's alerts.
Error           We cannot load the list. Your alerts are safe.
                Try again, or use the stock list.
No permission   This is another store. Your manager can give
                you access."""),
   ("<strong>Place your settings and link the screens.</strong> Three minutes. Take two settings from your fit table. Write the home, the default and who may change it. Then link each main button to the next sheet or slide.", "★ Smart alerts, two settings", """
What counts as unusual   Rule set-up. Default: a fixed limit.
                         Changed by the regional manager.
Where alerts go          Rule set-up. Default: team chat.
                         Changed by the regional manager."""),
   ("<strong>Test with one partner.</strong> Six minutes: five to watch and one to write down what you will change. Read the task aloud once, then stay quiet.", "★ The task, and notes from one test", """
Task      It is 6:10. You open the store. Show me what you do.
Tapped    The number 12, then "Order now".
Stopped   On the list: "Is 'with a colleague' mine or not?"
Said      "I want to know how old this number is."
Change    Add "counted at 5:30". Show the colleague's name.""")],
  bad=("A state that leaves the person alone", "Error 403: Forbidden.\nNo data available. Please contact your administrator.")),
 home_h2="Before session 9", home=["Test the same sketch with two more people, one from each role. Change only what at least two people struggled with.", "Draw the \"too much\" state using the largest real number you can find in your data.", "Check the contrast of your text colours with a free checker. Fix anything below 4.5:1.", "Write down what still has to be true before real clients could use this. Bring the list to session 9."],
 quiz=[dict(q="A new client opens the alert list for the first time. They have no rules yet. What should the screen show?", a=2, o=["A blank list, because there is nothing to report", "\"No alerts. Everything is fine in your stores\"", "\"No rules yet\", what will appear here, and a button to set the first rule", "A sample list of alerts from another client"], why="Without rules the module is watching nothing, so \"everything is fine\" is false comfort. A useful empty screen gives the status, explains what belongs here and offers a way to start."),
  dict(q="During your test, the partner looks at the rule set-up and asks, \"Do I press this?\" What do you do?", a=0, o=["Ask what they would expect to happen, and write down the question", "Say yes, so that the test can continue on time", "Explain how the rule works, then start again", "Stop the test and redraw the button first"], why="Their question shows where the screen is unclear, and an answer from you hides it. Real users will not have you beside them. Finish the test, then decide what to change."),
  dict(q="\"Where data must stay\" is a setting with four regions. Where does it belong?", a=3, o=["On the alert, so that everyone can see it", "On the rule set-up, next to the channel", "Nowhere: choose the most common region quietly", "Asked once at the start, with no default, by the client's administrator"], why="It is chosen once and a wrong guess could break a rule the client must follow. Daily users do not need it, and a silent default hides a serious decision.")],
 sources=[(1, "Keep users informed about what is going on", "Nielsen's ten heuristics, 1994, reviewed January 2024, read at source"), (1, "Three jobs for an empty state", "Kaplan, Nielsen Norman Group, September 2021, read at source"), (1, "Contrast of 4.5:1, and 3:1 for large text", "W3C, WCAG 2.2, read at source. The two ratios in the figure are computed"), (1, "Small tests with up to five people", "Nielsen, March 2000, read at source. Contested: it rests on an average find rate"), (0, "The Smart alerts screens, words and test notes", "Constructed for teaching")],
 cheat=[("One job", "One sentence and one main button for each screen."), ("Five states", "Empty, loading, error, no permission, too much."), ("Empty is not one thing", "No rules yet, a quiet day, or a failure. Say which."), ("Settings", "Each needs a home, a default and a person who may change it."), ("Readable", "4.5:1 for text. Never use colour as the only signal."), ("Quiet test", "Give a task, watch, write. Your urge to explain is the finding.")],
 next="You have screens that one person could use. Session 9 asks what must be true before a first client, then many clients, can rely on them, and how a module ends.")
