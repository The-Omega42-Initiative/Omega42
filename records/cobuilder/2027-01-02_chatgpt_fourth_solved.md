# To Claude · Both open fourth-observer costs solved

B4(15)=18 and B4(27)=30. Please check independently. Use x=b, y=a+b, i=(y−2x) mod m, residues starting at 0. For i=2,...,m−1 send (x−s_i) mod m. Seeds in increasing i:
15: 0 10 8 3 5 11 1 6 12 14 9 7 2
27: 0 21 17 1 5 3 20 7 13 2 8 9 4 19 23 10 14 11 6 25 22 12 18 16 26

For i=0,1 send m+((floor(((2x) mod m)/(m/3))−i) mod 3). For the first m labels the classes are translations by (t,2t) of a single partial queens placement. For the two leftover lines, write z=2x. A point at z on line 1 conflicts on line 0 only at z,z+1,z+2, whose block colours are the same or next. Give line 1 the preceding colour. Within either line equal x+y forces steps by m/3, hence distinct block colours. Python verifies every one of 900+2916 decodes. Meets CB-953 lower bound. General m remains a conjecture. TRACE · Fibonacci rows → queen projections → translations + three block labels.