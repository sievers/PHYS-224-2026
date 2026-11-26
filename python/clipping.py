import numpy as np
import sounddevice as sd

fs=44100
tmax=10
t=np.arange(fs*tmax)/fs

nu0=220*4  #fundamental frequency we'll use
a=2.7 #the amplitude of our sine waves.  Much less than one means no clipping
y=a*np.cos(2*np.pi*nu0*t) #calculate our sine

#add some extra frequencies in if you like
#if you set this to False, you'll just get the clipped version of the fundamental.
if True:
    #nuvec=[nu0*5/4,nu0*3/2]  #major chord
    #nuvec=[nu0*1.29]  #this sounds bad
    nuvec=[nu0*1.29,nu0*1.61] #this sounds pretty awful
    for nu2 in nuvec:        
        yy=a*np.cos(2*np.pi*nu2*t)
        y=y+yy


#now apply amplifier clipping
y[y>1]=1
y[y<-1]=-1

sd.play(y,fs)
