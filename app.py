import pygame
from PIL import Image
#playsong
pygame.init()
pygame.mixer.music.load("white_records-twinkle-twinkle-little-star-background-childrenx27s-music-30-sec-178225.mp3")
pygame.mixer.music.play()
pygame.mixer.music.get_busy()
#changesong
pygame.mixer.music.load("zephiramusic-tokyo-lofi-604786.mp3")
pygame.mixer.music.play()
#showart
pygame.display.init()
pygame.image.load("istockphoto-2167134269-612x612.jpg")
Image.open("istockphoto-2167134269-612x612.jpg")

#changeart
#connect

