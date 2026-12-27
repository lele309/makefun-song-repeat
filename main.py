from pathlib import Path

looped_track = "'Holocene' by Bon Iver — I loop it for the hush before 'you're in the house,' when the winter bus goes quiet and my breath fogs the window."
looped_destination = Path("/output/entry.txt")
looped_destination.parent.mkdir(parents=True, exist_ok=True)
looped_destination.write_text(looped_track.strip())
