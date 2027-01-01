import pygame
import tkinter as tk
from PIL import Image, ImageTk

pygame.mixer.init()

playlist = [
    {"title": "Too Serious",
        "song": "The_Neighbourhood_-_Too_Serious_(mp3.pm).mp3",
        "album": "ab67616d0000b2739b6ac98a52f62d5cb473da40.jpg"
    },
    {"title": "Everybody's Watching Me",
          "song": "The_Neighbourhood_-_Everybody_s_Watching_Me_(mp3.pm).mp3",
          "album": "ab67616d0000b2738265a736a1eb838ad5a0b921.jpg"
    },
    {"title": "Prey",
              "song": "The_Neighbourhood_-_Prey_(mp3.pm).mp3",
              "album": "ab67616d0000b2735260c62db020e5861a51556d.jpg"
    }
]

current = [0]

def play():
    curr_song=playlist[current[0]]

    window = tk.Tk()
    window.title("MP3 Player")
    window.configure(bg="#e8eef7")
    window.geometry("320x260")


    label = tk.Label(window, bg="white").grid(row=1, column=0, columnspan=3, pady=10)
    title=tk.Label(window, text="Play", font=("Arial", 12, "bold"), fg="#1a365d", bg="#e8eef7").grid(row=1, column=0, columnspan=3,pady=5)

    tk.Button(window, text="Previous Song", command=back).grid(row=2, column=0, padx=10, pady=10)
    tk.Button(window, text="Play",).grid(row=2, column=1, padx=10,pady=10)
    tk.Button(window, text="Next Song", command=skip).grid(row=2, column=2,padx=10, pady=10)

    pic=Image.open(curr_song["album"])
    pic2=ImageTk.PhotoImage(pic)
    label.configure(image=pic2)
    label.image=pic2

    pygame.mixer.music.load(curr_song["song"])
    pygame.mixer.music.play()

def skip():
    current[0]=current[0]+1
    play()

def back():
    current[0]=current[0]-1
    play()


    