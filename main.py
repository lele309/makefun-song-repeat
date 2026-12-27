from pathlib import Path

night_track = "'Holocene' by Bon Iver — forty-one plays on one night train, because that hush before 'you're in the house' made the dark windows feel like they were listening back."
night_target = Path("/output/entry.txt")
night_target.parent.mkdir(parents=True, exist_ok=True)
night_target.write_text(night_track.strip(), encoding="utf-8")
