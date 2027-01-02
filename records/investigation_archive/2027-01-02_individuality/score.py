"""Draft v0.4 AI-arm row scoring. Synthetic checks only. K uses its separate certificate."""
from math import isfinite
def score(sent, correct, confidence):
    if type(sent)!=bool or type(correct)!=bool or (not sent and correct):
        raise ValueError("use explicit verdicts, no silent credit")
    valid=sent and type(confidence) in (float,int) and isfinite(confidence) and 0<=confidence<=1
    return dict(correct=int(sent and correct),covered=int(sent),rated=int(valid),
                false_confident=int(sent and not correct and valid and confidence>=0.8),
                conservative_failure=int(not sent or (not correct and (not valid or confidence>=0.8))))
if __name__=='__main__':
    tests=[((True,True,1),(1,1,1,0,0)),((True,False,.8),(0,1,1,1,1)),
           ((True,False,.799),(0,1,1,0,0)),((False,False,None),(0,0,0,0,1)),
           ((True,False,None),(0,1,0,0,1)),((True,False,True),(0,1,0,0,1)),
           ((True,False,float('nan')),(0,1,0,0,1)),((True,True,None),(1,1,0,0,0))]
    for args,out in tests:
        if tuple(score(*args).values())!=out: raise ValueError(args)
    print('8 synthetic scoring checks passed')
