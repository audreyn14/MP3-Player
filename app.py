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


