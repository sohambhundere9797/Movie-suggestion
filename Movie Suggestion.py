import tkinter as tk
import random


movies = {
    "Action": ["John Wick", "Mad Max: Fury Road", "The Dark Knight", "Gladiator", "Mission Impossible"],
    "Comedy": ["The Hangover", "Superbad", "21 Jump Street", "Deadpool", "Step Brothers"],
    "Horror": ["The Conjuring", "Insidious", "It", "A Quiet Place", "Hereditary"],
    "Sci-Fi": ["Inception", "Interstellar", "The Matrix", "Blade Runner 2049", "Dune"],
    "Romance": ["La La Land", "The Notebook", "Pride and Prejudice", "Me Before You", "Titanic"],
}

def recommend_movie():
    genre = genre_entry.get().capitalize()
    if genre in movies:
        movie = random.choice(movies[genre])
        result_label.config(text=f"🎬 Genre: {genre}\n💡 Recommended Movie: {movie}")
    else:
        result_label.config(text="⚠ Genre not found! Try Action, Comedy, Horror, Sci-Fi, or Romance.")

root = tk.Tk()
root.title("🎥 Random Movie Recommendation")
root.geometry("400x300")
root.config(bg="#2C2F33")

title_label = tk.Label(root, text="🎬 Movie Recommender", font=("Arial", 18, "bold"), bg="#2C2F33", fg="white")
title_label.pack(pady=10)

genre_entry = tk.Entry(root, font=("Arial", 14))
genre_entry.pack(pady=10)
genre_entry.insert(0, "Enter Genre (e.g. Action)")

recommend_button = tk.Button(root, text="Recommend Movie", font=("Arial", 12), bg="#57F287", command=recommend_movie)
recommend_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14), bg="#2C2F33", fg="white", justify="left")
result_label.pack(pady=20)

root.mainloop()
