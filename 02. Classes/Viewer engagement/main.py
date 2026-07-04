import content

videos = [
    content.Content("French Revolution", 59000, 0.31, 287, False ),
    content.Content("Tax credits", 18000, 0.62, 85, False),
    content.Content("Unit circle", 61000, 0.42, 3, False),
    content.Content("Affect and effect", 47000, 0.48, 41, True),
    content.Content("2D lists", 24000, 0.37, 126, True),
    content.Content("Atoms", 90000, 0.18, 20, True)
]

top_video = None
top_score = 0

for video in videos:
    # Comments capture user interaction, which shows deeper engagement.
    score = video.views * video.avg_percent_watched 
    score += (10 * video.comments) 
    if video.is_new:
        score *= 1.3

    print(f"'{video.title}' has an engagement score of {round(score, 2)}.")

    if score > top_score:
        top_video = video
        top_score = score

print(f"\nYour channel's top video is '{top_video.title}'.")
