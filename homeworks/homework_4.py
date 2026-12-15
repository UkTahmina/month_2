from abc import ABC, abstractmethod

class File:
    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def get_file_info(self):
        pass

class TextFile(File):
    def open(self):
        print("Улыбающийся смайлика")

    def get_file_info(self):
        print(f"Тип файла: txt")

class ImageFile(File):
    def open(self):
        print(":)")

    def get_file_info(self):
        print(f"Тип файла: png")

class AudioFile(File):
    def open(self):
        print('Звук: "Ха-ха-ха"')

    def get_file_info(self):
        print(f"Тип файла: mp3")

class VideoFile(File):
    def open(self):
        print("Действие: *смайлик улыбается*")

    def get_file_info(self):
        print(f"Тип файла: mp4")


files = [
    TextFile(),
    ImageFile(),
    AudioFile(),
    VideoFile()
]

for file in files:
    file.open()
    file.get_file_info()
    print()

# Не получится создать объект File и объекты класса ArchiveFile, тк не все обязательные методы выполняются
