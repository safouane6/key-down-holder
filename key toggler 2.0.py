import keyboard
import time
#safwen key down holder
#press a button to hold it down repress it to stop it


while True:

    event = keyboard.read_event()
    if event.event_type == keyboard.KEY_DOWN : #and (event.name=="a" or event.name=="w" or event.name=="d"):  you can precise which buttons u want to be able to hold down here
        x=event.name
        n1=0
        ok1=True
    
        while ok1 :
            if n1==0 :
                time.sleep(0.1) 
        
            keyboard.send(x, True, False)
        
        
        
            if keyboard.is_pressed(x) and n1>0:
                ok1=False

                time.sleep(0.1)
        
            time.sleep(0.03)
        

            if keyboard.is_pressed(x) and n1>0:
                ok1=False

                time.sleep(0.1)

            n1=n1+1
        if n1!=0 :
            time.sleep(0.09)


