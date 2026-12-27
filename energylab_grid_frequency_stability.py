def simulate(loss_mw,system_mw=5000,inertia_h=4.0,droop=0.04):
    f=50.0; dt=0.05; nadir=50; rocof=None; gov=0
    for step in range(int(30/dt)):
        t=step*dt
        gov_target=min(loss_mw, (50-f)/ (droop*50)*system_mw*0.6) if f<50 else 0
        gov+=(gov_target-gov)*dt/4.0                       # governor lag
        imbalance=gov-loss_mw + (50-f)*system_mw*0.01      # load damping
        dfdt=imbalance/system_mw*50/(2*inertia_h)
        if step==1: rocof=dfdt
        f+=dfdt*dt; nadir=min(nadir,f)
    return nadir,f,rocof
def main():
    for loss in (100,300,600):
        nadir,final,rocof=simulate(loss)
        print(f"Trip {loss} MW: initial RoCoF {rocof:.3f} Hz/s, nadir {nadir:.3f} Hz, settles {final:.3f} Hz" + ("  [below 49.5 Hz relay risk]" if nadir<49.5 else ""))
if __name__=="__main__": main()
