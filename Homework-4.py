from abc import ABC, abstractmethod


class File(ABC):
    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def get_file_info(self):
        pass


class TextFile(File):
    def __init__(self, name="notes.txt", content="Привет, мир!"):
        self.name = name
        self.content = content

    def open(self):
        print(f"Открыт текстовый файл {self.name}:")
        print(self.content)

    def get_file_info(self):
        print(f"Текстовый файл: {self.name}, символов: {len(self.content)}")


class ImageFile(File):
    def __init__(self, name="cat.png", width=800, height=600):
        self.name = name
        self.width = width
        self.height = height

    def open(self):
        print(f"Открыто изображение {self.name}:")
        print(" /\\_/\\")
        print("( o.o )")
        print(" > ^ <")

    def get_file_info(self):
        print(f"Изображение: {self.name}, размер: {self.width}x{self.height}")


class AudioFile(File):
    def __init__(self, name="song.mp3", duration=180):
        self.name = name
        self.duration = duration

    def open(self):
        print(f"Воспроизводится аудио {self.name}...")

    def get_file_info(self):
        print(f"Аудио: {self.name}, длительность: {self.duration} сек")


class VideoFile(File):
    def __init__(self, name="movie.mp4", duration=3600, resolution="1920x1080"):
        self.name = name
        self.duration = duration
        self.resolution = resolution

    def open(self):
        print(f"Воспроизводится видео {self.name}...")

    def get_file_info(self):
        print(f"Видео: {self.name}, {self.resolution}, длительность: {self.duration} сек")


class ArchiveFile(File):
    # реализован только open(), get_file_info() нет
    def open(self):
        print("Архив распаковывается...")


files = [
    TextFile(),
    ImageFile(),
    AudioFile(),
    VideoFile(),
]

for f in files:
    f.open()
    f.get_file_info()
    print()

# Что произойдёт при создании File?
try:
    File()
except TypeError as e:
    print("File():", e)

# Почему нельзя создать ArchiveFile?
try:
    ArchiveFile()
except TypeError as e:
    print("ArchiveFile():", e)