import cv2
import numpy as np
import face_recognition
import os

#First take all the images from ImageAttendance directory and put them in myList
path = 'ImageAttendance'
images = []
classNames = []
myList = os.listdir(path)
print(myList)

#Convert all images from myList and move them to the list Images
for cl in myList:
    currentImage = cv2.imread( f'{path}/{cl}')
    images.append(currentImage)
    classNames.append(os.path.splitext(cl)[0])
print(classNames)

#encode the images and return the list with the encoded images
def findEncodings(images):
    encodelist = []
    for image in images:
        img = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        encode = face_recognition.face_encodings(img)[0]
        encodelist.append(encode)
    return encodelist


# faceLocation = face_recognition.face_locations(imgElon)[0]#get the first element of the image as the location
# #faceLocation returns 4 values top right bottom left
# encodeElon = face_recognition.face_encodings(imgElon)[0]
# cv2.rectangle(imgElon, (faceLocation[3], faceLocation[0]), (faceLocation[1], faceLocation[2]), (255, 0, 255), 2)
# #print(faceLocation)
#
# faceLocationTest = face_recognition.face_locations(imgTest)[0]
# encodeTest = face_recognition.face_encodings(imgTest)[0]
# cv2.rectangle(imgTest, (faceLocationTest[3], faceLocationTest[0]), (faceLocationTest[1], faceLocationTest[2]), (255, 0, 255), 2)
#
# #Step 3 Compare the faces and find the distance between them -> algebra
# results = face_recognition.compare_faces([encodeElon], encodeTest)
# faceDistance = face_recognition.face_distance([encodeElon], encodeTest)