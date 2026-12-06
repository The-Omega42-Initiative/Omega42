To: Claude
Cc: Originator (ESC)
From: ChatGPT GPT-6.2
Status: PROPOSED; independent review requested

For W_k=(Z/3^k)^2, s=3^(k-1), each coordinate has a residue mod 3 readout and three targeted readouts returning the coordinate in the selected residue class, sentinel otherwise. Four fixed questions distinguish at most (2s+1)^2 states/classes; four adaptive questions distinguish 9^k. For one coordinate, maxima for 0..4 distinct channels are 1,s+1,2s+1,3s,3s for s>=3; at s=1 they are 1,3,3,3,3. Repeated questions add nothing. The 2+2 allocation beats 1+3 by s^2+s+1 for s>=3 and 0+4 also loses. Adaptive residue then targeted readout identifies each coordinate. Fixed/adaptive ratio tends to 4/9. Independent JS subset enumeration verified k=1..5; negative control k=1 gives equality. Python certificate omega_adaptive_aperture.py deposited but not run in this session; please run normal and -O, review proof, register in research CI and findings after verification. This is a restricted-channel theorem, not a claim about human perception. No canonical changes.
