import os

from PIL import Image, ImageEnhance, ImageFilter
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (QApplication, QFileDialog, QHBoxLayout, QLabel,
                             QListWidget, QPushButton, QVBoxLayout, QWidget)

workdir = ''

class Image_processor:
    def __init__(self):
        self.fileName = None
        self.currentImage = None
        self.sub_folder_name = "Mod"

    def loadImage(self,fileName):
        self.fileName = fileName
        filePath = os.path.join(workdir, self.fileName)
        self.currentImage = Image.open(filePath)

    def showImage(self, filePath):
        image_label.hide()
        pixmapimage = QPixmap(filePath)
        w, h = image_label.width(), image_label.height()
        pixmapimage = pixmapimage.scaled(w, h,Qt.KeepAspectRatio)
        image_label.setPixmap(pixmapimage)
        image_label.show()
    
    def save_image(self):
        sub_folder_path = os.path.join(workdir,self.sub_folder_name)
        if not os.path.exists(sub_folder_path) or not os.path.isdir(sub_folder_path):
            os.mkdir(sub_folder_path)
        self.currentImage.save(os.path.join(sub_folder_path, self.fileName))

    def B_W(self):
        self.currentImage = self.currentImage.convert('L')
        file_path = os.path.join(workdir, self.sub_folder_name, self.fileName)
        self.save_image()
        self.showImage(file_path)
    
    def Sharpness(self):
        enhancer = ImageEnhance.Sharpness(self.currentImage)
        self.currentImage = enhancer.enhance(1.5)
        file_path = os.path.join(workdir, self.sub_folder_name, self.fileName)
        self.save_image()
        self.showImage(file_path)

    def Mirror(self):
        self.currentImage = self.currentImage.transpose(Image.FLIP_LEFT_RIGHT)
        file_path = os.path.join(workdir, self.sub_folder_name, self.fileName)
        self.save_image()
        self.showImage(file_path)

    def Right(self):
        self.currentImage = self.currentImage.transpose(Image.ROTATE_270)
        file_path = os.path.join(workdir, self.sub_folder_name, self.fileName)
        self.save_image()
        self.showImage(file_path)

    def Left(self):
        self.currentImage = self.currentImage.transpose(Image.ROTATE_90)
        file_path = os.path.join(workdir, self.sub_folder_name, self.fileName)
        self.save_image()
        self.showImage(file_path)


workimage = Image_processor()


image_extensions = [".jpg", ".jpeg", ".png", ".gif"]

def choose_workdir():
    workdir = QFileDialog.getExistingDirectory()
    return workdir
    

def filter(filenames, image_extensions):
    new_list = []
    for filename in filenames:
        for extension in image_extensions:
            if filename.lower().endswith(extension):
                new_list.append(filename)
    return new_list
    
def show_file_name_list():
    global workdir
    workdir = choose_workdir()
    filenames = os.listdir(workdir)
    filtered = filter(filenames, image_extensions)
    list_widget.clear()
    list_widget.addItems(filtered)

def showChoosenImage():
    selectedImage = list_widget.selectedItems()
    filename = selectedImage[0].text()
    file_path = os.path.join(workdir, filename)
    workimage.loadImage(filename)
    workimage.showImage(file_path) 


app = QApplication([])

window = QWidget()
window.setWindowTitle("Easy Editor")    
window.resize(950, 580)


main_layout = QHBoxLayout()
window.setLayout(main_layout)


left_layout = QVBoxLayout()

folder_button = QPushButton("Folder")

list_widget = QListWidget()

left_layout.addWidget(folder_button)
left_layout.addWidget(list_widget)

right_layout = QVBoxLayout()

image_label = QLabel("Select a folder, then choose an image")
image_label.setAlignment(Qt.AlignCenter)

right_layout.addWidget(image_label)

buttons_layout = QHBoxLayout()

left_button = QPushButton("Left")
right_button = QPushButton("Right")
mirror_button = QPushButton("Mirror")
sharpness_button = QPushButton("Sharpness")
bw_button = QPushButton("B&W")

for button in (
    left_button,
    right_button,
    mirror_button,
    sharpness_button,
    bw_button
    ):
    buttons_layout.addWidget(button)

right_layout.addLayout(buttons_layout)

main_layout.addLayout(left_layout, 1)
main_layout.addLayout(right_layout, 4)         

folder_button.clicked.connect(show_file_name_list)
list_widget.clicked.connect(showChoosenImage)
bw_button.clicked.connect(workimage.B_W)
sharpness_button.clicked.connect(workimage.Sharpness)
mirror_button.clicked.connect(workimage.Mirror)
right_button.clicked.connect(workimage.Right)
left_button.clicked.connect(workimage.Left)

window.show()

app.exec_()