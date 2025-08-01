import cv2
import mediapipe as mp
import time
import math
import pyautogui
from enum import IntEnum
import mouse


class Gesture(IntEnum):
    FIST=0                 #move
    INDEX_GESTURE=1        #click
    TOW_CLOSE_FINGER=2     #double click
    V_GESTURE= 3           #right click
    THREE_FINGERS=4        #hold
    FOUR_FINGER_UP=6       #scroll wheel
    SMALL_FINGER_UP=7      #scroll up
    THUMB_UP=8             #scroll down
    SHORTCUT1=9            #thumb and small up
    SHORTCUT2=10           #thumb and index up

class handDetector():
    prev_hand = None
    current_gesture = None
    gesFlag=True
    holdFlag=False
    scrollFlag=False

    def __init__(self):
        self.mpHands = mp.solutions.hands
        self.hands = self.mpHands.Hands(max_num_hands = 1,min_detection_confidence=0.5, min_tracking_confidence=0.5)
        self.mpDraw = mp.solutions.drawing_utils
        self.tipIds = [4, 8, 12, 16, 20]
        
    def findHands(self, img, draw=True):
        imgRGB = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)
        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                if draw:
                    self.mpDraw.draw_landmarks(img, handLms,self.mpHands.HAND_CONNECTIONS)
        return img
    
    def handOnScreen(self):
        if self.results.multi_hand_landmarks:
            return True
        else:
            return False
        
    def findPosition(self, img, handNo=0, draw= True ):
        xList = []
        yList = []
        bbox = []
        self.lmList = []
        if self.results.multi_hand_landmarks:
            myHand = self.results.multi_hand_landmarks[handNo]
            for id, lm in enumerate(myHand.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x*w), int(lm.y*h)
                xList.append(cx)
                yList.append(cy)
                self.lmList.append([id, cx, cy]) 
                if draw:
                    cv2.circle(img, (cx, cy), 5, (255, 255, 0), cv2.FILLED)
            xmin, xmax = min(xList), max(xList)
            ymin, ymax = min(yList), max(yList)
            bbox = xmin, ymin, xmax, ymax
            if draw:
                cv2.rectangle(img, (bbox[0],bbox[1]),(bbox[2]+20, bbox[3]+20), (255, 255, 0), 2)
        return self.lmList

    def fingersUp(self):
        fingers = []

        # Thumb
        if self.lmList[self.tipIds[0]][1] > self.lmList[self.tipIds[0] - 1][1]:
            fingers.append(0)
        else:
            fingers.append(1)

        # 4 fingers
        for id in range(1, 5):
            if self.lmList[self.tipIds[id]][2] < self.lmList[self.tipIds[id] - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)
        return fingers
    
    def get_dist(self,point):
        if self.results.multi_hand_landmarks:
            myHand = self.results.multi_hand_landmarks[0]
            dist = (myHand.landmark[point[0]].x - myHand.landmark[point[1]].x)**2
            dist += (myHand.landmark[point[0]].y - myHand.landmark[point[1]].y)**2
            dist = math.sqrt(dist)
            return dist
    
    def get_dz(self,point):
        if self.results.multi_hand_landmarks:
            myHand = self.results.multi_hand_landmarks[0]
            return abs(myHand.landmark[point[0]].z - myHand.landmark[point[1]].z)
        
    def get_position(self):
        point = 0
        position = [self.results.multi_hand_landmarks[0].landmark[point].x , self.results.multi_hand_landmarks[0].landmark[point].y]
        sx,sy = pyautogui.size()
        x_old,y_old = pyautogui.position()
        x = int(position[0]*sx)
        y = int(position[1]*sy)

        if self.prev_hand is None:
            self.prev_hand = x,y

        delta_x = x - self.prev_hand[0]
        delta_y = y - self.prev_hand[1]

        distsq = delta_x**2 + delta_y**2
        ratio = 1
        self.prev_hand = [x,y]

        if distsq <= 25:
            ratio = 0
        elif distsq <= 900:
            ratio = 0.07 * (distsq ** (1/2))
        else:
            ratio = 2.1
        x , y = x_old + delta_x*ratio , y_old + delta_y*ratio
        return (x,y)
    
    def gestureDetecation(self,img):
        self.findPosition(img)
        fingers = self.fingersUp()
        if fingers == [0,0,0,0,0]:
            current_gesture = Gesture.FIST
        elif fingers == [0,1,1,0,0]:
            point = [[8,12],[5,9]]
            dist1 = self.get_dist(point[0])
            dist2 = self.get_dist(point[1])
            ratio = dist1/dist2
            if ratio > 1.7:
                current_gesture = Gesture.V_GESTURE
            else:
                if self.get_dz([8,12]) < 0.1:
                    current_gesture =  Gesture.TOW_CLOSE_FINGER
        elif fingers == [1,1,1,0,0]:
            current_gesture = Gesture.THREE_FINGERS
        elif fingers == [0,1,1,1,1]:
            current_gesture = Gesture.FOUR_FINGER_UP
        elif fingers == [0,1,0,0,0]:
            current_gesture = Gesture.INDEX_GESTURE
        elif fingers == [1,0,0,0,0]:
            current_gesture = Gesture.THUMB_UP
        elif fingers == [0,0,0,0,1]:
            current_gesture = Gesture.SMALL_FINGER_UP
        elif fingers == [1,0,0,0,1]:
            current_gesture = Gesture.SHORTCUT1
        elif fingers == [1,1,0,0,0]:
            current_gesture = Gesture.SHORTCUT2
        else:
            current_gesture=None

        return current_gesture
    
    def mouse(self,img):
        x , y =self.get_position() 
        current_gesture=self.gestureDetecation(img)
        #####rest flags#####
        if current_gesture != Gesture.THREE_FINGERS and self.holdFlag:
            self.holdFlag= False
            pyautogui.mouseUp(button="left")
        elif current_gesture != Gesture.FOUR_FINGER_UP and self.scrollFlag:
            self.scrollFlag= False
            pyautogui.mouseUp(button="middle")
        ####################

        #####move#####
        if current_gesture == Gesture.FIST:
            self.gesFlag=True           
            mouse.move(x, y)
        #####left click#####
        elif current_gesture == Gesture.INDEX_GESTURE and self.gesFlag:
            mouse.click()
            self.gesFlag=False
        #####right click#####
        elif current_gesture == Gesture.V_GESTURE and self.gesFlag: 
            mouse.right_click()
            self.gesFlag=False
        #####double click#####       
        elif current_gesture == Gesture.TOW_CLOSE_FINGER and self.gesFlag:
            mouse.double_click()
            self.gesFlag=False
        #####hold#####
        elif current_gesture == Gesture.THREE_FINGERS:
            if not self.holdFlag : 
                self.holdFlag = True
                pyautogui.mouseDown(button="left")
            mouse.move(x, y)
        #####scroll wheel######
        elif current_gesture == Gesture.FOUR_FINGER_UP:
            if not self.scrollFlag : 
                self.scrollFlag = True
                pyautogui.mouseDown(button="middle")
            mouse.move(x, y)
        #####scrol up#####   
        elif current_gesture == Gesture.SMALL_FINGER_UP and self.gesFlag:
            pyautogui.press("pgup")
            self.gesFlag=False
        ####scroll down#####
        elif current_gesture == Gesture.THUMB_UP and self.gesFlag == True:
            pyautogui.press("pagedown")
            self.gesFlag=False

def main():
    pTime = 0
    cTime = 0
    cap = cv2.VideoCapture(0)
    detector = handDetector()
    while True:
        success, img = cap.read()
        img = detector.findHands(img)
        lmList = detector.findPosition(img)
        # if len(lmList) !=0:
        #     print(lmList[4])

        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime

        cv2.putText(img, str(int(fps)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3,
                    (255, 0, 255), 3)

        cv2.imshow("Image", img)
        cv2.waitKey(1)


if __name__ == "__main__":
    main()