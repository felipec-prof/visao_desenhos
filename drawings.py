import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import cv2
import numpy as np

mp_hands = mp.tasks.vision.HandLandmarksConnections
mp_drawing = mp.tasks.vision.drawing_utils
mp_drawing_styles = mp.tasks.vision.drawing_styles

MARGIN = 10  # pixels
FONT_SIZE = 1
FONT_THICKNESS = 1
HANDEDNESS_TEXT_COLOR = (88, 205, 54) # vibrant green

square = [[0,0],[0,0],[0,0],[0,0]]
points_list = [[]]
nova_linha = False

def draw_landmarks_on_image(rgb_image, detection_result):
  hand_landmarks_list = detection_result.hand_landmarks
  annotated_image = np.copy(rgb_image)
  handedness_list = detection_result.handedness

  # Loop through the detected hands to visualize.
  for idx, hand_landmarks in enumerate(hand_landmarks_list):

    hand = handedness_list[idx][0].category_name

    if hand == "Left":
        #polegar
        square[0][0] = round(hand_landmarks[4].x,3)
        square[0][1] = round(hand_landmarks[4].y,3)

        #index
        square[1][0] = round(hand_landmarks[8].x,3)
        square[1][1] = round(hand_landmarks[8].y,3)

        square[2][0] = round(hand_landmarks[12].x,3)
        square[2][1] = round(hand_landmarks[12].y,3)

    if hand == "Right":
        #square[2][0] = round(hand_landmarks[4].x,3)
        #square[2][1] = round(hand_landmarks[4].y,3)

        square[3][0] = round(hand_landmarks[8].x,3)
        square[3][1] = round(hand_landmarks[8].y,3)


    # Draw the hand landmarks.
    #mp_drawing.draw_landmarks(
    #  annotated_image,
    #  hand_landmarks,
    #  mp_hands.HAND_CONNECTIONS,
    #  mp_drawing_styles.get_default_hand_landmarks_style(),
    #  mp_drawing_styles.get_default_hand_connections_style())


  return annotated_image

camera = cv2.VideoCapture(0)
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
options = vision.HandLandmarkerOptions(base_options=base_options,
                                       num_hands=2,
                                       min_hand_detection_confidence=0.3,
                                       min_hand_presence_confidence=0.3,
                                       min_tracking_confidence=0.3)
detector = vision.HandLandmarker.create_from_options(options)

def pts(ponto):
    ptX = (
        int(square[ponto][0] * w),
        int(square[ponto][1] * h)
    )
    return ptX

def drawCircle(ponto, cor):
    cv2.circle(frame_bgr, ponto, 10, cor, thickness=2, lineType=cv2.LINE_8, shift=0)

def calculoPosi(posi1, posi2):

    dx = abs((posi1[0]) - (posi2[0]))
    dz = abs((posi1[1]) - (posi2[1]))
    total = dx + dz

    calc_media = total / 3

    return calc_media

while True:
    ret, frame = camera.read()

    frame = cv2.flip(frame, 1)

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=frame_rgb
    )

    detection_result = detector.detect(mp_image)
    annotated_image = draw_landmarks_on_image(mp_image.numpy_view(), detection_result)

    frame_bgr = cv2.cvtColor(annotated_image, cv2.COLOR_RGB2BGR)

    h, w = frame_bgr.shape[:2]
    drawCircle(pts(1), (255, 0, 0))
    drawCircle(pts(0), (255, 0, 0))
    drawCircle(pts(2), (255, 0, 0))
    drawCircle(pts(3), (0, 255, 0))

    
    if 0 < calculoPosi(pts(1), pts(0)) < 15:
      if nova_linha:
        points_list[len(points_list)-1].append(pts(3))
      else:
         points_list.append([])
         nova_linha = True
    else:
       nova_linha = False

    if 0 < calculoPosi(pts(2), pts(0)) < 15:
      points_list = [[]]

    for i in points_list:
      linha = np.array(i, dtype=np.int32)
      linha = linha.reshape((-1, 1, 2))

      cv2.polylines(frame_bgr, [linha], isClosed=False, color=(0, 255, 0), thickness=3)

    cv2.imshow("Camera", frame_bgr)

    key = cv2.waitKey(1)
    match key:
        case 27:
            break
        case 32:
            points_list = []

camera.release()
cv2.destroyAllWindows()