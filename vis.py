import time as tm
import sounddevice as sd
import numpy as np

aud_rate = 44100    #audio sample per sec
aud_chunk = 1024    

print(" MAKE SOME NOISE!!")

def aud_caller(indata, frames, time, status):
    if status:
        print(status)
        
    volume = np.linalg.norm(indata)*100
    
    meter = "[]"*int(volume)
    print(meter, end = "\r")
    
with sd.InputStream(callback = aud_caller,
                    device = 8,
                    channels = 2,
                    samplerate = aud_rate,
                    blocksize = aud_chunk,
                    loopback = True
):
    while True:
        tm.sleep(0.1)
      
        
    
     