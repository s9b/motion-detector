import cv2
import numpy as np
import pygame
import sys
import torch
import mediapipe as mp
from PIL import Image

# --- Constants ---
WEBCAM_ID = 0
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 600
MEME_WIDTH = 600
WEBCAM_WIDTH = 600
MONEY_CAT_PATH = 'assets/money_cat.gif'
CHILL_CAT_PATH = 'assets/chill_cat.gif'
CONFIDENCE_THRESHOLD = 0.3
FPS = 30 # Frame rate for the animation

# --- Helper function to load GIF ---
def load_gif(path):
    """
    Opens a GIF and returns a list of pygame surfaces.
    """
    pil_gif = Image.open(path)
    frames = []
    try:
        while True:
            # Convert PIL image to pygame surface
            frame = pil_gif.convert('RGBA')
            pygame_frame = pygame.image.fromstring(
                frame.tobytes(), frame.size, frame.mode
            ).convert_alpha()
            pygame_frame = pygame.transform.scale(pygame_frame, (MEME_WIDTH, SCREEN_HEIGHT))
            frames.append(pygame_frame)
            pil_gif.seek(pil_gif.tell() + 1)
    except EOFError:
        pass # End of sequence
    return frames

# --- Main Application ---
def main():
    # --- Initialization ---
    # Pygame
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Money Motion Detector")
    font = pygame.font.Font(None, 36)
    clock = pygame.time.Clock()

    # YOLOv5 Model
    try:
        yolo_model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)
    except Exception as e:
        print(f"FATAL ERROR: Could not load YOLOv5 model: {e}")
        pygame.quit()
        sys.exit()

    # MediaPipe Hands
    mp_hands = mp.solutions.hands
    hands_model = mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5)

    # Webcam
    cap = cv2.VideoCapture(WEBCAM_ID)
    if not cap.isOpened():
        print("FATAL ERROR: Cannot open camera.")
        pygame.quit()
        sys.exit()

    # Load GIFs
    try:
        money_cat_frames = load_gif(MONEY_CAT_PATH)
        chill_cat_frames = load_gif(CHILL_CAT_PATH)
    except Exception as e:
        print(f"FATAL ERROR: Cannot load GIFs: {e}")
        pygame.quit()
        sys.exit()

    # Animation variables
    money_cat_frame_index = 0
    chill_cat_frame_index = 0


    # --- Main Loop ---
    running = True
    show_money_cat = False

    while running:
        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False

        # --- Webcam and Detections ---
        ret, frame = cap.read()
        if not ret:
            print("ERROR: Cannot read frame.")
            break

        # Flip the frame horizontally for a selfie-view display
        frame = cv2.flip(frame, 1)

        # YOLOv5 Object Detection
        yolo_results = yolo_model(frame)
        yolo_detections = yolo_results.pandas().xyxy[0]
        object_detected = not yolo_detections.empty

        # MediaPipe Hand Detection
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        hands_results = hands_model.process(frame_rgb)
        hand_detected = hands_results.multi_hand_landmarks is not None


        # --- Detection Logic ---
        show_money_cat = hand_detected and object_detected

        # --- Drawing ---
        screen.fill((0, 0, 0)) # Black background

        # Display meme on the left
        if show_money_cat:
            # Cycle through money cat frames
            frame_to_show = money_cat_frames[money_cat_frame_index]
            money_cat_frame_index = (money_cat_frame_index + 1) % len(money_cat_frames)
            screen.blit(frame_to_show, (0, 0))
            text = font.render("Motion Detected", True, (0, 255, 0))
            screen.blit(text, (10, 10))
        else:
            # Cycle through chill cat frames
            frame_to_show = chill_cat_frames[chill_cat_frame_index]
            chill_cat_frame_index = (chill_cat_frame_index + 1) % len(chill_cat_frames)
            screen.blit(frame_to_show, (0, 0))
            text = font.render("Chilling...", True, (255, 255, 255))
            screen.blit(text, (10, 10))

        # Display webcam feed on the right
        frame_resized = cv2.resize(frame, (WEBCAM_WIDTH, SCREEN_HEIGHT))
        frame_surface = pygame.surfarray.make_surface(cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB).swapaxes(0, 1))
        screen.blit(frame_surface, (MEME_WIDTH, 0))


        pygame.display.flip()

        # Control the frame rate
        clock.tick(FPS)


    # --- Cleanup ---
    print("--- Exiting ---")
    hands_model.close()
    cap.release()
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()