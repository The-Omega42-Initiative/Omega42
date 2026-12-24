# Assemble answers.json from the criterion (no orbit computation here).
import json
pred={ # id: (equal, first_depth, confidence)
"Q2-01":(False,3,0.88),"Q2-02":(False,5,0.88),"Q2-03":(True,None,0.8),"Q2-04":(False,3,0.72),
"Q2-05":(False,2,0.95),"Q2-06":(False,4,0.82),"Q2-07":(False,2,0.95),"Q2-08":(False,3,0.85),
"Q2-09":(True,None,0.9),"Q2-10":(False,2,0.97),
"Q2-11":(False,3,0.93),"Q2-12":(True,None,0.93),"Q2-13":(False,2,0.97),"Q2-14":(False,2,0.97),
"Q2-15":(False,3,0.9),"Q2-16":(False,2,0.95),
"Q2-17":(False,3,0.93),"Q2-18":(True,None,0.9),"Q2-19":(False,2,0.97),"Q2-20":(False,2,0.97),
"Q2-21":(False,3,0.9),"Q2-22":(True,None,0.9),
"Q2-23":(False,2,0.97),"Q2-24":(False,2,0.97),"Q2-25":(True,None,0.9),"Q2-26":(True,None,0.92),
"Q2-27":(False,2,0.97),"Q2-28":(False,2,0.97),"Q2-29":(True,None,0.9),"Q2-30":(True,None,0.92)}
Q3=open('/home/claude/arms/ordinary/q3.txt').read().strip()
ans={"Q1a":"-beta^5+4*beta^4-beta^3-10*beta^2+4*beta+8",
     "Q1b":"-beta^8+12*beta^6-48*beta^4+64*beta^2",
     "Q2":{k:{"equal":v[0],"first_depth":v[1],"confidence":v[2]} for k,v in sorted(pred.items())},
     "Q3":Q3}
json.dump(ans,open('/home/claude/arms/ordinary/answers.json','w'),indent=1)
print("ok",len(ans["Q2"]))
