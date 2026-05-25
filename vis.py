import time as tm
import sounddevice as sd
import numpy as np

aud_rate = 48000   #audio sample per sec
aud_chunk = 1024    

print(" MAKE SOME NOISE!!")

def aud_caller(indata, frames, time, status):
    if status:
        print(status)
        
    bar = np.linalg.norm(indata)*100
    
    meter = "[]"*int(bar)
    print(meter, end = "\r")
    
with sd.InputStream(
    device=17,
    callback=aud_caller,
    channels=2,
    samplerate=aud_rate,
    blocksize=aud_chunk,
    ):
    
    while True:
        tm.sleep(0.1)
      
        
    
     