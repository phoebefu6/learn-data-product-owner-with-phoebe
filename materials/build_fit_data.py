#!/usr/bin/env python3
"""Constructed data for the module fit bench: 10 needs, 12 current clients, 6 next clients."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
N = [("login", "How people sign in", "single sign-on"), ("region", "Where data must stay", "Singapore"),
     ("language", "Screen language", "English"), ("source", "Where the data comes from", "cloud warehouse"),
     ("channel", "Where alerts go", "team chat"), ("roles", "Who may do what", "three standard roles"),
     ("approval", "Sign-off before an alert goes live", "one approver"), ("retention", "How long history is kept", "1 year"),
     ("branding", "Client's own look", "logo and colour"), ("logic", "What counts as unusual", "fixed limit")]
S, E = "single sign-on", "email and password"
W, L, P, F, X, T = "cloud warehouse", "lakehouse", "operational database", "ERP files", "spreadsheets", "event stream"
R3, RC = "three standard roles", "custom roles"
O1, O2, NO = "one approver", "two approvers", "none"
LC, FT = "logo and colour", "full custom theme"
FX, PC, SE, OM = "fixed limit", "percent change", "seasonal pattern", "client's own model"
known = [
 ("Grocer", 60, E, "Singapore", "English", W, "team chat", R3, NO, "1 year", NO, PC),
 ("Bank", 240, S, "Singapore", "English", P, "team chat", RC, O2, "7 years", FT, OM),
 ("Clinic group", 70, S, "Singapore", "English", P, "email", R3, O1, "7 years", NO, FX),
 ("Haulier", 45, E, "Singapore", "English", F, "text message", R3, NO, "90 days", NO, FX),
 ("Hotel chain", 65, S, "EU", "English", W, "email", R3, NO, "1 year", NO, SE),
 ("Fashion retailer", 55, E, "EU", "English", W, "team chat", R3, NO, "1 year", LC, PC),
 ("Energy firm", 90, S, "Australia", "English", T, "webhook", R3, O1, "1 year", NO, SE),
 ("Insurer", 110, S, "EU", "English", L, "email", RC, O1, "7 years", NO, PC),
 ("Telecom", 95, S, "Singapore", "Thai", L, "webhook", R3, O1, "90 days", NO, SE),
 ("School network", 30, E, "Australia", "English", X, "email", R3, NO, "1 year", NO, FX),
 ("Airline", 100, S, "US", "English", W, "team chat", R3, NO, "90 days", NO, PC),
 ("Manufacturer", 80, S, "US", "English", F, "team chat", R3, NO, "1 year", NO, FX)]
nxt = [
 ("Pharmacy chain", S, "Singapore", "English", W, "team chat", R3, O1, "1 year", NO, PC),
 ("Property firm", E, "Singapore", "English", "CRM export", "email", R3, NO, "90 days", NO, FX),
 ("Port operator", S, "EU", "English", "sensor feed", "team chat", R3, NO, "1 year", NO, SE),
 ("Food delivery", S, "US", "English", T, "on-call pager", R3, NO, "90 days", NO, PC),
 ("University", S, "Australia", "English", L, "email", R3, NO, "1 year", NO, FX),
 ("Public agency", "smart card", "Singapore", "English", "mainframe extract", "email", RC, O2, "7 years", NO, FX)]
ids = [n[0] for n in N]
costs = dict(base_build=6, base_upkeep=2, fixed_build=1, fixed_upkeep=.25, setting_build=1, setting_build_per_value=.75,
  setting_upkeep_per_value=.25, addon_build=5, addon_upkeep=1.5, branch_build=3, branch_upkeep=2,
  base_live=1, addon_live=3, branch_live=4, nightly=1200, cap_build=34, cap_upkeep=9, cap_live=4)
al = lambda x: {i: x for i in ids}
mixed = dict(login="setting", region="setting", language="fixed", source="addon", channel="setting", roles="fixed",
  approval="setting", retention="setting", branding="decline", logic="setting")
rungs = [dict(id="r0", name="Everything fixed", design=al("fixed")),
 dict(id="r1", name="Yes to everyone, in custom code", design=al("fixed"), yes=True),
 dict(id="r2", name="Everything is a setting", design=al("setting")),
 dict(id="r3", name="Everything is an add-on", design=al("addon")),
 dict(id="r4", name="Sorted need by need", design=mixed)]
json.dump(dict(needs=[dict(id=a, label=b, default=c) for a, b, c in N],
  known=[dict(id=c[0], worth=c[1], v=dict(zip(ids, c[2:]))) for c in known],
  next=[dict(id=c[0], v=dict(zip(ids, c[1:]))) for c in nxt], costs=costs, rungs=rungs),
  open(os.path.join(HERE, "fit-data.json"), "w"), indent=1)
