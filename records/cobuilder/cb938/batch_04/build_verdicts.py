"""Assemble verdicts_04.json from the base table below and the per-check result files
(results_<id>.json, each {"verdict","recomputed","not_recomputed","scripts","note"})."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
batch = json.load(open(os.path.join(ROOT, "records/cobuilder/cb938/batch_04.json")))

NR = "not reached in this pass"
# id -> (verdict, prior, contribution, superseded_by, significance, destination, note)
B = {
"cb336_transfer_qualification": ("PREVIOUSLY VERIFIED (CB-339)", "CB-339", "C conventional parity reasoning on a weighted cycle; P trial-design proposal", "CB-339 (planar T-join and NP-hardness extension)", "LOW: textbook cycle-parity result used as a development control", "archive", "CB-339 reran the instrument (240 checks) and checked the closed form by brute force on 300 random loops. Arithmetic of the stated totals also holds: 8*(2^3+...+2^12)=65472 assignments, 3*8*(3+...+12)=1800."),
"cb337_qualification_handoff": ("PREVIOUSLY VERIFIED (CB-339)", "CB-339", "P trial-evidence metadata checker; administration of the trial handoff", "CB-347 (five-condition trial protocol v3)", "LOW: metadata-shape checker on synthetic cells", "archive", "CB-339 reran the instrument (195 checks) and accepted and applied the CB-332 scope correction (P(M)=(1-(1-2p)^M)/2 exceeds 1/2 for p>1/2, odd M)."),
"cb338_mathematical_trace": ("PREVIOUSLY VERIFIED (CB-339)", "CB-339", "P mathematical-trace prototype (arithmetic replay checker)", "CB-342 (CBG-31 standing trace requirement)", "MEDIUM: origin of the mandatory trace requirement, now CBG-31", "PenTOME pathway", "CB-339 reran the instrument (181 checks) and extended it with instrument-evidence nodes."),
"cb340_self_knowledge_audit": ("PREVIOUSLY VERIFIED (CB-342)", "CB-342", "O counterexample to a universal self-snapshot statement; C cardinality bound", "CB-343/CB-347 (B-23 relational self-knowledge)", "MEDIUM: corrected an overbroad statement in a TOME pilot; feeds B-23", "P0108 unification paper", "CB-342 reran the instrument (391 checks) and accepted the reachable-set correction."),
"cb341_internal_observer": ("PREVIOUSLY VERIFIED (CB-343)", "CB-343", "X chosen reversible observer coupling; D 5/8 law forced by the mod-3 lift of the Fibonacci tower", "CB-343 (7/8 optimal coupling census)", "MEDIUM: first exact internal-observer law, entered in B-23", "P0108 unification paper", "CB-343 re-derived reversibility, conjugacy and the 5/8 fraction at depths 1 to 3 and reran the instrument (2,211,753 checks)."),
"cb344_reciprocal_observer": ("PREVIOUSLY VERIFIED (CB-347)", "CB-347", "X chosen reciprocal feedback family; census over F3", "CB-347 (similarity classes of the five 7/8 couplings)", "MEDIUM: part of B-23", "P0108 unification paper", "CB-347 reran the instrument and reproduced the 81-matrix census (six reach 7/8)."),
"cb346_law_discovery": ("PREVIOUSLY VERIFIED (CB-347)", "CB-347", "X known feedback family; D four-readings-or-never identifiability", "CB-347 (law discovery through one number)", "MEDIUM: exact identifiability statement, part of B-23", "P0108 unification paper", "CB-347 recounted 432/162/54 and 314928/118098/91854 by grouping full histories; CB-350 checked 22/27 = 594/729."),
"cb349_philosophy_reframing": ("PREVIOUSLY VERIFIED (CB-350)", "CB-350", "I editorial crosswalk and successor-paper proposal", "CB-350 (Philosophy IV published)", "MEDIUM: source of the Philosophy IV paper", "website", "All cited figures come from CB-329/340/341/343/344/346, each verified in CB-343, CB-347 or CB-350; CB-350 rechecked 22/27."),
"cb351_public_appeal": ("NOT COMPUTABLE", "CB-352", "I public positioning; external survey statistics", "CB-352 (applied)", "LOW: messaging and positioning", "website", "No finite mathematical statement. CB-352 checked the NBER and Pew figures against their sources."),
"cb-355_editorial_ratification_review": ("NOT COMPUTABLE", "", "administration: ratification relay and residual checks", "", "LOW: editorial administration", "archive", "No finite statement."),
"cb-369_readme_vision_audit": ("NOT COMPUTABLE", "CB-370", "I README editorial audit", "CB-370 (README applied)", "LOW: editorial", "website", "Token counts refer to a specific blob and are not mathematical statements; not recomputed."),
"cb-382_godel_publication": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "I public philosophy paper proposal", "CB-383/CB-385 (v2, v3), CB-399 (published)", "MEDIUM: public paper on finite observability versus undecidability", "website", "CB-398 reproduced the finite statements of the Goedel paper (v3) and checked the OEIS references."),
"cb353_tone_and_principle_audit": ("NOT COMPUTABLE", "CB-354", "I website tone audit", "CB-354 (applied), CBG-32", "LOW: editorial", "website", "No finite mathematical statement."),
"cb356_emblem": ("NOT COMPUTABLE", "CB-357", "website emblem animation", "CB-357 (browser-verified and released)", "LOW: presentation", "website", "No finite statement; CB-357 verified behavior in a browser."),
"cb358_collective_philosophy_authority": (None, "CB-362 (instrument rerun only)", "I programme proposals; C binomial majority toy model", "CB-362 (CBG-33 applied)", "LOW: toy majority model; programme text", "PenTOME pathway", ""),
"cb359_intelligence_frontier": ("NOT COMPUTABLE", "CB-362", "I public article", "CB-362 (released)", "LOW: article; N(g)=2^g is illustrative only", "website", "Only an illustrative growth formula; CB-362 checked 2^10=1024 in the demonstration."),
"cb360_visual_utility_audit": (None, "CB-362 (instrument rerun only)", "P Seven Veils coach; I utility audit", "CB-362 (coach deployed)", "LOW: game coach and tool audit", "website", ""),
"cb361_visual_commons": (None, "CB-362", "website visual library; orbit structure of T mod 9", "CB-362 (living Visual Commons)", "LOW: artwork", "website", ""),
"cb365_qwen_first_contact": ("NOT COMPUTABLE", "", "I review of an external first-contact critique", "CB-367/CB-368", "LOW: editorial", "archive", "No finite statement; prior-art links not assessed."),
"cb366_qwen_second_assessment": (None, "CB-368 (code histogram), CB-399 (instrument filed)", "C matrix powers; code weight census", "CB-367/CB-368", "LOW: corrections of arithmetic in an external review", "archive", ""),
"cb367_first_contact_implementation": ("PREVIOUSLY VERIFIED (CB-368)", "CB-368", "administration: implementation brief", "CB-368 (implemented)", "LOW: implementation brief", "website", "CB-368 recomputed all homepage figures (B-05, F-21 120/255 with 24 at minimum 9, code census {0:1,18:8,22:72})."),
"cb371_levinthal_navigation": ("PREVIOUSLY VERIFIED (CB-375)", "CB-375", "C kinetic toy models; X ΩRAFT proposal", "CB-375 (Levinthal consolidation)", "MEDIUM: origin of ΩRAFT", "papers register", "CB-375 reproduced CB-371 to CB-373, including RT ln 1e6 = 8.1814 and the independent-site table."),
"cb372_raft_hidden_kinetics": ("PREVIOUSLY VERIFIED (CB-375)", "CB-375", "C standard Markov lumpability counterexample", "CB-375", "LOW: standard counterexample", "archive", "CB-375 reproduced the formulas (1 versus 101; 1+1/(2w))."),
"cb376_hubble_closure": (None, "CB-378 (CB-377 figures only)", "C cosmological proxy computation; O two-ruler obstruction in a three-bin proxy", "CB-378 (Hubble navigation of record)", "MEDIUM: conditional obstruction in a fixed-ionization proxy; prior art FFAT", "papers register", ""),
"cb379_relational_closure": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "C nested feasibility; D native one-bit fibers", "F-29 (CB-399)", "LOW: standard nesting logic with a native example", "archive", "CB-398 reproduced all 4 statements."),
"cb380_minimum_observation": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "D native minimum observation depths", "F-29 (CB-399)", "MEDIUM: exact fixed versus adaptive optimum for the native channel", "P0108 unification paper", "CB-398 reproduced all 6 statements."),
"cb381_observer_census": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "D complete binary observer census", "F-29 (CB-399); overlaps F-21", "MEDIUM: exact census", "P0108 unification paper", "CB-398 reproduced all 8 statements."),
"cb383_perspectival_incompleteness": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "D finite observability example; I Goedel paper revision", "F-30 (CB-399)", "LOW: small example; wording corrected", "website", "CB-398 reproduced under the binary-predicate reading (correction appended)."),
"cb384_collective_completeness": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "D collective completeness census (hub structure)", "F-30 (CB-399)", "MEDIUM: exact complementarity census", "P0108 unification paper", "CB-398 reproduced all 10 statements."),
"cb385_collision_certificates": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "D collision certificates", "F-30 (CB-399)", "MEDIUM: exact certificate explaining the hub", "P0108 unification paper", "CB-398 reproduced all 6 statements."),
"cb386_valuation_observers": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "D valuation observers on the 3-adic tower, with all-depth proof", "F-31 (CB-399)", "HIGH: all-depth injectivity proof on the tower, accepted by CB-398", "P0108 unification paper", "CB-398 reproduced all 5 statements and accepted the lifting proof."),
"cb387_compressed_observer": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "D compressed single-channel observer at every depth; O inverse-limit negative control", "F-31 (CB-399)", "HIGH: one binary channel identifies every state at every finite depth (proof accepted by CB-398)", "P0108 unification paper", "CB-398 reproduced all 7 statements."),
"cb388_adaptive_resolution": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "C ternary simplex code on native phase rows", "F-32 (CB-399); overlaps CB-253", "LOW: standard code", "archive", "CB-398 reproduced all 8 statements."),
"archive_classification": ("NOT COMPUTABLE", "", "administration: archive classification", "", "LOW: administration", "archive", "No finite statement."),
"cb389_adaptive_verification": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "C SEC-DED code and Plotkin bound on native rows", "F-32 (CB-399)", "LOW: standard coding theory", "archive", "CB-398 reproduced all 11 statements."),
"cb390_correlated_error": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "C common-mode fault obstruction; group majority census", "F-32 (CB-399); overlaps F-24", "MEDIUM: common-shift obstruction relevant to verification design", "PenTOME pathway", "CB-398 reproduced all 9 statements."),
"cb391_geometry_of_evidence": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "C structured-fault identifiability criterion; native census", "F-32 (CB-399)", "MEDIUM: fault-support certificates", "PenTOME pathway", "CB-398 reproduced all 6 statements."),
"cb392_model_uncertainty": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "C system identification on a native law family", "F-33 (CB-399)", "LOW: standard identification", "archive", "CB-398 reproduced all 7 statements."),
"cb393_minimal_realization": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "C Berlekamp-Massey / Hankel rank census", "F-33 (CB-399)", "LOW: classical theory", "archive", "CB-398 reproduced all 6 statements."),
"cb394_nonlinear_representation": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "C nonlinear reversible laws over F3; minimal transition queries", "F-33 (CB-399)", "LOW: finite census", "archive", "CB-398 reproduced all 9 statements and corrected the example polynomial (f = a+1+2b+b^2)."),
"cb395_representational_economy": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "D/C Pareto frontier of reversible laws; sign symmetry", "F-34 (CB-399); proof superseded by CB-396 identity", "MEDIUM: shows economy alone does not select the plus sign", "P0108 unification paper", "CB-398 reproduced all 9 statements; period proof replaced via B = S A^-1 S."),
"cb396_uniqueness_audit": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "D B = S A^-1 S; O P1-P4 do not select p = 3 alone", "F-34 (CB-399); MF-49 P5 convention", "HIGH: led to the explicit minimum-prime convention P5 in the Core", "P0108 unification paper", "CB-398 reproduced all 6 statements; CB-399 applied the P5 wording."),
"cb397_selection_independence": ("PREVIOUSLY VERIFIED (CB-398)", "CB-398", "O countermodels d=2, d=10; D GL2(F3) has no order 24", "F-34 (CB-399, trace-class proof)", "MEDIUM: independence of selection principles", "P0108 unification paper", "CB-398 reproduced all 5 statements; CB-399 supplied the Cayley-Hamilton proof."),
"cb401_omega_ut": ("PREVIOUSLY VERIFIED (CB-611)", "CB-611", "C positional truth-mask encoding; X ΩUT frames", "CB-402/CB-611", "LOW: elementary encoding", "PenTOME pathway", "CB-611 claude_verify_cb401.py: masks 62769, 60576, 4959, 2766, 36015, 4959; 65,536 round trips; depth 6."),
"cb403_omega_ut_composition": (None, "CB-610 (instrument replay only)", "C classical model-set logic; X ΩUT context frames", "CB-415 (corrected instance count accepted)", "LOW: elementary model-set counting", "PenTOME pathway", ""),
"cb404_omega_ut_semantics": (None, "CB-610 (instrument replay only)", "X controlled multilingual grammar; P ΩUT translation fixture", "", "LOW: development fixtures, no held-out corpus", "PenTOME pathway", ""),
"cb405_omega_ut_coherence": (None, "CB-610 (instrument replay only)", "C finite model checking; C parity-check code over Z/9", "CB-406", "LOW: elementary; overlaps F-32/CB-400", "PenTOME pathway", ""),
"cb406_omega_check_inquiry": (None, "CB-610 (instrument replay only)", "D native repair discrimination census", "CB-415 (mod-4 zero-class explanation)", "LOW: small native census", "PenTOME pathway", ""),
"cb407_omega_check_robust": (None, "CB-610 (instrument replay only)", "D native prefix distance spectrum; X six-law probe family", "CB-408, CB-411", "MEDIUM: prefix distances of the native code, later generalized", "P0108 unification paper", ""),
"cb408_tower_and_interpretive_provenance": (None, "CB-610 (instrument replay only)", "D tower distance spectrum 6*3^(k-1); I RLHF provenance methodology", "CB-414 (zero-set census)", "MEDIUM: exact distance law at every tested depth with proof sketch", "P0108 unification paper", ""),
"cb409_speculation_and_historical_reconciliation": (None, "CB-610 (instrument replay only)", "I exploration policy; C statement-status counting", "CB-410 (ratified exploratory freedom)", "LOW: elementary counts; policy", "PenTOME pathway", ""),
"cb410_geometric_ai": (None, "CB-610 (instrument replay only)", "P exact-result statement checker prototype", "CB-412 (Qwen corrections)", "LOW: bounded conformance test", "PenTOME pathway", ""),
"cb411_omega_genesis": (None, "CB-610 (instrument replay only)", "D schedule distance formula d(S)=|S|-max mod-4 occupancy, forced by T^4=-I mod 3", "CB-414 (general depths, cost optimization)", "MEDIUM: exact formula for every subset; standard coding theory specialization", "P0108 unification paper", ""),
"cb412_qwen_review_and_delivery_gate": (None, "CB-610 (instrument replay, gate selftest)", "P delivery-fidelity gate; C coverage census", "", "MEDIUM: delivery gate prototype for TOME traces", "PenTOME pathway", ""),
"cb413_qwen_update_raft_selection": (None, "CB-610 (instrument replay only)", "X ranking of archived ΩRAFT R^2 values", "CB-415 (signature baseline caveat)", "LOW: arithmetic on archived values", "papers register", ""),
"cb414_cost_optimal_observation": (None, "CB-610 (instrument replay only)", "D zero-set census 2(3^e-1); C cost-optimal schedule design", "", "MEDIUM: general zero-set count, prior-art overlap with ring-linear codes", "P0108 unification paper", ""),
"cb415_decoder_and_qwen_audit": (None, "CB-610 (instrument replay only)", "C pair-reconstruction decoder; D compressed-sensor prefixes; O open conjecture 2P/3-6", "", "MEDIUM: open conjecture on compressed-sensor prefixes", "P0108 unification paper", ""),
}
for x in batch:
    B.setdefault(x["investigation"], (None, "", "", "", "", "", ""))

out = []
for x in batch:
    inv = x["investigation"]
    verdict, prior, contrib, sup, sig, dest, note = B[inv]
    rec = dict(investigation=inv, files=x["files"], commits=x["commits"], verdict=verdict,
               recomputed=[], not_recomputed=[], scripts=[], prior=prior, contribution=contrib,
               superseded_by=sup, significance=sig, destination=dest, note=note)
    rf = os.path.join(HERE, "results_%s.json" % inv)
    if os.path.exists(rf):
        r = json.load(open(rf))
        for k in ("verdict", "recomputed", "not_recomputed", "scripts", "contribution", "superseded_by", "significance", "destination"):
            if r.get(k):
                rec[k] = r[k]
        if r.get("note"):
            rec["note"] = (rec["note"] + " " + r["note"]).strip()
    if rec["verdict"] is None:
        rec["verdict"] = "NOT YET RECOMPUTED"
        rec["not_recomputed"] = [{"statement": "all statements", "reason": NR}]
    out.append(rec)
p = os.path.join(ROOT, "records/cobuilder/cb938/verdicts_04.json")
json.dump(out, open(p, "w"), indent=1, ensure_ascii=False)
json.load(open(p))
from collections import Counter
print(len(out), Counter(o["verdict"].split(" (")[0] for o in out))
