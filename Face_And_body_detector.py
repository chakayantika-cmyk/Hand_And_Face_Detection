
import cv2
import mediapipe as mp

# MediaPipe modules
mp_face = mp.solutions.face_mesh
mp_hands = mp.solutions.hands
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

# Webcam
cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Face drawing style
face_points = mp_drawing.DrawingSpec(
    color=(180, 100, 255),
    thickness=1,
    circle_radius=1
)

face_lines = mp_drawing.DrawingSpec(
    color=(255, 150, 180),
    thickness=1,
    circle_radius=0
)

# Hand drawing style
hand_points = mp_drawing.DrawingSpec(
    color=(100, 30, 80),
    thickness=1,
    circle_radius=2
)

hand_lines = mp_drawing.DrawingSpec(
    color=(255, 100, 180),
    thickness=2,
    circle_radius=0
)

# Pose drawing style
pose_points = mp_drawing.DrawingSpec(
    color=(255, 0, 255),
    thickness=1,
    circle_radius=1
)

pose_lines = mp_drawing.DrawingSpec(
    color=(180, 0, 255),
    thickness=2,
    circle_radius=0
)

# Initialize detectors
with mp_face.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
) as face_mesh, mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
) as hands, mp_pose.Pose(
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
) as pose:

    while cap.isOpened():

        success, frame = cap.read()

        if not success:
            break

        # Mirror webcam
        frame = cv2.flip(frame, 1)

        # Convert BGR to RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detect face, hands and pose
        face_results = face_mesh.process(rgb)
        hand_results = hands.process(rgb)
        pose_results = pose.process(rgb)

        # Face mesh
        if face_results.multi_face_landmarks:
            for face_landmarks in face_results.multi_face_landmarks:

                mp_drawing.draw_landmarks(
                    frame,
                    face_landmarks,
                    mp_face.FACEMESH_TESSELATION,
                    landmark_drawing_spec=face_points,
                    connection_drawing_spec=face_lines
                )

        # Hand detection
        if hand_results.multi_hand_landmarks:
            for hand_landmarks in hand_results.multi_hand_landmarks:

                mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS,
                    landmark_drawing_spec=hand_points,
                    connection_drawing_spec=hand_lines
                )

        # Upper body pose
        if pose_results.pose_landmarks:

            landmarks = pose_results.pose_landmarks.landmark

            # Draw shoulder line
            left_shoulder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER]
            right_shoulder = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER]

            h, w, _ = frame.shape

            x1 = int(left_shoulder.x * w)
            y1 = int(left_shoulder.y * h)

            x2 = int(right_shoulder.x * w)
            y2 = int(right_shoulder.y * h)

            cv2.line(
                frame,
                (x1, y1),
                (x2, y2),
                (255, 0, 255),
                2
            )

        # Show webcam
        cv2.imshow("Raw Webcam Feed", frame)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()
