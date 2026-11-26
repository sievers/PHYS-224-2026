import numpy as np
#from scipy.io import wavfile
#from matplotlib import pyplot as plt
import sounddevice as sd
#plt.ion()

fs=44100

mylen=5
t=np.arange(mylen*fs)*1.0/fs
nu=880 #central pitch
nu2=nu*1.5  #pitch at end of frequency ramp.  can be either larger or less than nu.  rising works better for me

#generate frequency ramp
nuvec=nu+np.linspace(0,1,len(t))*(nu2-nu)

#find phase vs time from d phi/dt = nu(t)
dphi=nuvec*np.pi*2/fs
phi=np.cumsum(dphi) #cumsum gives us phi(t)
v1=np.cos(phi)  #this is the pitch ramp
v2=np.cos(2*np.pi*t*nu)  #this is the constant frequency
tot=(v1+v2)/2 #add them together

#this part just fades in the tone to avoid a jarring bang at the beginning.
#you could skip if desired
t_rise=0.35
n_rise=int(t_rise*fs)
vec=np.linspace(0,1,n_rise)
risevec=0.5-0.5*np.cos(vec*np.pi)
tot[:len(risevec)]=tot[:len(risevec)]*risevec

#the power of sd compels you.
sd.play(tot)
