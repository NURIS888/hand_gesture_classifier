# Photo guide: how to take your gesture photos at home

Goal: **about 100 photos per gesture, 400 in total** (each of you takes about 50 per gesture). It takes about 30–40 minutes for two people.

## The 4 gestures
| Folder name | Gesture | How to show it |
|---|---|---|
| `rock` | ✊ fist | All fingers closed, thumb folded over the fingers (not sticking up). |
| `paper` | ✋ open palm | All 5 fingers open and spread a little. |
| `scissors` | ✌️ V sign | Index and middle finger up and apart, others closed. |
| `thumbs_up` | 👍 like | Fist with the thumb pointing up clearly. |

## Rules for every photo
- **One hand per photo**, filling roughly a third to a half of the frame.
- Distance from camera to hand: **30–60 cm**.
- Hand fully inside the frame (no cut-off fingers).
- Photo in focus (tap the hand on the screen before shooting).
- Save as **JPG**. On iPhone: Settings → Camera → Formats → **Most Compatible** (HEIC also works in the notebook, but JPG is safer).

## Add variety (this is what makes the model good)
Change **one thing every few photos**. Never take 10 identical photos in a row, because near-copies end up in both train and test and make the score look better than it is.
- **Hands:** both people, left hand and right hand.
- **Angle:** straight to the camera, turned a little left/right, tilted (up to about 30°), from slightly above or below.
- **Distance:** closer (about 30 cm) and further (about 60 cm).
- **Background:** plain wall, wooden table, sofa, bookshelf, kitchen, clothes in the background.
- **Light:** daylight near a window, ceiling lamp in the evening, desk lamp from the side.
- Optional: with a ring, watch or sleeve visible.

A good plan per person per gesture (about 50 photos): 5 rooms or backgrounds × 2 hands × 5 photos with different angles and distances.

## Also take a few extra "hard" photos
For the error-analysis section it helps if the test set has some hard cases: a dark room, a thumb pointing at the camera, fingers close together for scissors, a skin-coloured background. Do not overdo it; about 5 per gesture is enough.

## Keep a separate set for the demo
Take **5–10 new photos** on a different day or in a room you did not use, and **do not** put them in the dataset. Use them in the demo during the defence: they prove the model works on new data.

## Folder structure
```
gestures/
  paper/
  rock/
  scissors/
  thumbs_up/
```
Copy the photos from your phones into these folders (Google Photos → download, or USB cable), then upload the whole `gestures` folder to Google Drive as `MyDrive/gestures`.
Folder names must be exactly as written above (lowercase, underscore in `thumbs_up`).

## Optional: public data
Your own photos are enough to pass. If you want more data, the public **HaGRID** dataset ([github.com/ai-forever/hagrid](https://github.com/ai-forever/hagrid)) has the matching gestures `fist` → rock, `palm` → paper, `peace` → scissors, `like` → thumbs_up. Its photos show the whole person, so crop the hand first, and put them in the same folders with a `pub_` prefix in the file name. Say in the report how many images are yours and how many are public.
