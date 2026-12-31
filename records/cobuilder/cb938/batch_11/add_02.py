import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/'
add('omega_propagate_cross_depth','PARTLY AGREES',[('one representative per orbit of W_h: (3^h+1)/2 queries','(3^h+1)/2','orbit counts 2,5,14,41,122,365 at h=1..6 equal (3^h+1)/2')],
 not_recomputed=[('Hölder propagation bound and adaptive lower bound','analytic argument; checked by reading, not by computation')],
 scripts=[S+'omega_propagate.py',S+'omega_propagate.out'],contribution='C sampling bound applied to native orbits',significance='LOW: standard covering argument',destination='archive')
add('omega_propagate_xiv_signature','AGREES',[('states/signature classes k=1..6','9/2, 81/5, 729/14, 6561/41, 59049/122, 531441/365','same; every signature class is exactly one orbit at every k')],
 scripts=[S+'omega_propagate.py',S+'omega_propagate.out'],contribution='D native orbit classification (valuation and normalized N^2)',superseded_by='omegazero_v_orbit_address uses it (CB576 complete invariant, already known)',significance='MEDIUM: complete orbit invariant, a restatement of CB576',destination='P0108 unification paper')
W=[S+'replay/omegaweb/']
add('omegaweb_batch001_dispatch','AGREES',[('gate exit 0 iff full-read receipts for every item, else 1','exit 0 / 1','CLI with no receipts exit 1; with five valid receipts closed=true; one missing covered 4/5'),('gate checks reviewer prefix and nonempty fields','yes','wrong prefix and blank anchor rejected')],
 not_recomputed=[('eight synthetic function tests','test file not deposited; own tests used instead')],scripts=W,contribution='P instrument (administration)',significance='LOW: administration',destination='archive')
add('omegaweb_claim_gate','NOT YET RECOMPUTED',not_recomputed=[('ten synthetic checks of claim_gate.js','test cases not deposited; manifest format not specified in the record; not replayed in this pass')],
 contribution='P instrument (administration)',significance='LOW',destination='archive')
add('omegaweb_instrument_realization','PARTLY AGREES',[('819 singleton roundtrips at n=3,9,27','819 pass','819/819 via spectralAudit with axis frequencies (Claude driver)'),('line counts depth 1..4','4,12,36,108','4,12,36,108 (reading: free rank-one submodules of (Z/3^k)^2)')],
 not_recomputed=[('NumPy unitarity/covariance residuals, ranks 1,3,9,27,81 and depth-2 cumulative 9..81','P0006 model of these quantities not defined in the record')],
 scripts=W+[S+'replay/omega_spectral_aperture/',S+'web_lines.out'],contribution='P instrument; C counting',significance='LOW',destination='PenTOME pathway')
add('omegaweb_p0006_review','NOT COMPUTABLE',contribution='I review administration',significance='LOW',destination='archive',note='Review of P0006 by the author family; no finite statement of its own.')
add('omegaweb_scheduler_ratification','AGREES',[('active batch resumes; cursor 5, next 002','yes','resumed:true, OMEGAWEB-BATCH-001, cursor 5, next_batch 2'),('blocked items stay out, empty queue gives null, input not mutated','yes','yes (Claude driver)')],
 scripts=W,contribution='P instrument (administration)',significance='LOW',destination='archive')
print('ok')
