from pathlib import Path

train_track = "'Holocene' by Bon Iver, looped through a whole night train: that soft 'you're in the house' turned every dark window into a room I almost lived in."
train_path = Path("/output/entry.txt")
train_path.parent.mkdir(parents=True, exist_ok=True)
train_path.write_text(train_track.strip(), encoding="utf-8")
