import pygame
#playsong
pygame.mixer.init()

pygame.mixer.music.load("The_Neighbourhood_-_Prey_(mp3.pm).mp3")
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    pygame.time.wait(100)


pygame.mixer.music.load("The_Neighbourhood_-_Everybody_s_Watching_Me_(mp3.pm).mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.wait(100)


pygame.mixer.music.load("The_Neighbourhood_-_Too_Serious_(mp3.pm).mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.wait(100)


#player
def playsong():
    pygame.mixer.music.unpause

def pausesong():
    pygame.mixer.music.stop()

import tkinter as tk

window = tk.Tk()
window.title("MP3 PLayer")


button = tk.Button(window, text="Pause", width=25, command=pausesong)
button.pack()

window.mainloop()

