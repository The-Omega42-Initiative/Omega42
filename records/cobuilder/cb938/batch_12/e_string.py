import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entry import put
S=["records/cobuilder/cb938/batch_12/string_series.py","records/cobuilder/cb938/batch_12/string_series.txt"]
put("string_quantum_obstruction","AGREES",[
 ("pairs mod 3,9,27 pass s(Ax,Ay)=-s, s(A^2x,A^2y)=s","81, 6561, 531441, all pass","81, 6561, 531441, 0 failures"),
 ("one-step preservation counts","33, 945, 26001","33, 945, 26001"),
 ("truncated oscillator [a,a+]=I-d|d-1><d-1|, d=3,9,27,81","exact on d-1 states, top 1-d, trace 0","exact on d-1, top 1-d, trace 0")],
 [("antiunitary lift of A, no Virasoro","structural/interpretive statements")],S,prior="",contribution="C, O (finite-dimensional CCR obstruction; truncation chosen)",significance="LOW: conventional obstruction; Weil quantization already CB-828 to CB-842",destination="P0108 unification paper",note="Statements scoped correctly; no string quantization statement.")
put("string_reciprocal_mapping","AGREES",[
 ("orbit periods of seed (2,5), k=1..5; total","8,24,72,216,648; 968","8,24,72,216,648; 968"),
 ("Laplacian gaps 4sin^2(pi/N)",".585786437626905, .0681483474218634, .007610603816508936, .000846099835598846, .00009401698554769338","identical to all printed digits"),
 ("swap J commutes with T mod 9; N(Jx)=N(x)","1/81; 21/81","1/81; 21/81")],
 [("max reflection spectral discrepancy 2.23e-15","floating-point artifact of the author's code")],S,contribution="C, O (classical cycle wave model; swap is not T-duality)",significance="LOW: conventional; correctly negative on string identification",destination="P0108 unification paper")
put("string_worldsheet_action","AGREES",[
 ("sites N^2 for N=8..648","64,576,5184,46656,419904","64,576,5184,46656,419904"),
 ("Fourier null-mode counts p=+-q mod N","14,46,142,430,1294","14,46,142,430,1294 (= 2N-2; also by numeric symbol zeros)")],
 [("Euler equation and traveling-wave span","analytic; standard discrete wave equation")],S,contribution="C, X (adopted product worldsheet and action)",significance="LOW: conventional discrete wave equation",destination="P0108 unification paper")
