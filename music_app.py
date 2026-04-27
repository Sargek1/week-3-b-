class Track:
    total_tracks_created = 0

    def __init__(self, title, duration):
        self._title = title
        self._duration = duration
        self._play_count = 0

        Track.total_tracks_created += 1

    def title(self):
        return self._title

    def duration(self):
        return self._duration

    def play_count(self):
        return self._play_count

    def play(self):
        self._play_count += 1
        print(f"▶ Playing: {self._title}")

    def __str__(self):
        minutes = self._duration // 60
        seconds = self._duration % 60
        return f"{self._title} ({minutes}:{seconds:02d})"

    def __repr__(self):
        return f"Track({self._title}, {self._duration})"

    def __eq__(self, other):
        return (
            isinstance(other, Track)
            and self._title == other._title
            and self._duration == other._duration
        )


class Song(Track):
    def __init__(self, title, duration, artist, album):
        super().__init__(title, duration)
        self._artist = artist
        self._album = album

    def play(self):
        self._play_count += 1
        print(f"♪ Now playing {self}")

    def __str__(self):
        minutes = self._duration // 60
        seconds = self._duration % 60
        return f"{self._title} — {self._artist} ({minutes}:{seconds:02d})"


class Podcast(Track):
    def __init__(self, title, duration, host, episode):
        super().__init__(title, duration)
        self._host = host
        self._episode = episode

    def play(self):
        self._play_count += 1
        print(f"🎙 Streaming {self}")

    def __str__(self):
        return f"Ep {self._episode}: {self._title} — hosted by {self._host}"


class Playlist:
    def __init__(self, name, tracks=None):
        self.name = name

        if tracks is None:
            self._tracks = []
        else:
            self._tracks = tracks

    def add(self, track):
        self._tracks.append(track)

    def remove(self, title):
        for track in self._tracks:
            if track.title() == title:
                self._tracks.remove(track)
                return

        raise ValueError("No track with that title was found.")

    def total_duration(self):
        total = 0

        for track in self._tracks:
            total += track.duration()

        return total

    def most_played(self):
        if len(self._tracks) == 0:
            return None

        return max(self._tracks, key=lambda track: track.play_count())

    def __len__(self):
        return len(self._tracks)

    def __contains__(self, title):
        for track in self._tracks:
            if track.title() == title:
                return True

        return False

    def __iter__(self):
        return iter(self._tracks)

    def __add__(self, other):
        combined_tracks = []

        for track in self._tracks:
            if track not in combined_tracks:
                combined_tracks.append(track)

        for track in other._tracks:
            if track not in combined_tracks:
                combined_tracks.append(track)

        return Playlist(f"{self.name} + {other.name}", combined_tracks)

    def __str__(self):
        output = f"Playlist: {self.name}\n"

        for index, track in enumerate(self._tracks, start=1):
            output += f"{index}. {track}\n"

        total_seconds = self.total_duration()
        minutes = total_seconds // 60
        seconds = total_seconds % 60

        output += f"Total: {minutes}:{seconds:02d}"

        return output


def main():
    song1 = Song("Numb", 185, "Linkin Park", "Meteora")
    song2 = Song("Just Pretend", 204, "Bad Omens", "The Death of Peace of Mind")
    song3 = Song("Can You Feel My Heart", 228, "Bring Me The Horizon", "Sempiternal")
    podcast1 = Podcast("Python Basics", 1500, "Code Talk", 3)

    playlist1 = Playlist("Workout Mix", [song1, song2])
    playlist2 = Playlist("Study Mix", [song3, podcast1])

    song1.play()
    song2.play()
    song3.play()
    podcast1.play()

    song1.play()

    print("\nTotal tracks created:")
    print(Track.total_tracks_created)

    print("\nPlaylist 1:")
    print(playlist1)

    print("\nTesting len(playlist1):")
    print(len(playlist1))

    print("\nTesting title in playlist:")
    print("Numb" in playlist1)

    print("\nTesting iteration:")
    for track in playlist1:
        print(track)

    combined_playlist = playlist1 + playlist2

    print("\nCombined Playlist:")
    print(combined_playlist)

    most_played_track = combined_playlist.most_played()

    print("\nMost played track:")
    print(most_played_track)


main()