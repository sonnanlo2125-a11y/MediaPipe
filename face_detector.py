#!/usr/bin/env python
# -*- coding: utf-8 -*-

import cv2
import mediapipe as mp

# =========================================
# 🧩 Mediapipe 초기화 (Face Mesh)
# =========================================
# 얼굴 메쉬 솔루션을 불러옵니다.
mp_face_mesh = mp.solutions.face_mesh
# 드로잉 유틸리티를 불러옵니다.
mp_drawing = mp.solutions.drawing_utils
# 드로잉 스타일을 불러옵니다.
mp_styles = mp.solutions.drawing_styles

# FaceMesh 객체를 생성하고 초기화합니다.
# static_image_mode=False: 동영상/라이브 스트림 입력 (성능 최적화)
# max_num_faces=1: 한 번에 감지할 최대 얼굴 개수
# refine_landmarks=True: 눈, 입술 주변 랜드마크를 더욱 세밀하게 보정
face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False, 
    max_num_faces=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5,
    refine_landmarks=True
)

# =========================================
# 📸 카메라 연결
# =========================================
# 동영상 파일을 사용하거나 기본 카메라 (0)를 사용합니다.
# 카메라를 사용하려면 아래 줄의 주석을 해제하세요.
cap = cv2.VideoCapture(0)
# cap = cv2.VideoCapture("video_file.mp4")  # 동영상 파일 사용 시

print("📷 카메라 스트림 시작 — ESC를 눌러 종료합니다.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("⚠️ 프레임을 읽지 못했습니다. 카메라 연결을 확인하거나 동영상 재생이 끝났습니다.")
        break

    # BGR → RGB 변환 (MediaPipe는 RGB 입력을 기대합니다)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # 얼굴 메쉬 검출 수행
    result = face_mesh.process(image_rgb)
    
    # 처리 결과를 다시 BGR로 변환하여 OpenCV가 표시할 수 있도록 합니다.
    # image = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR) # BGR 변환 생략 (아래 그리기 함수가 BGR 이미지에 바로 그립니다)

    # 🧑‍💻 얼굴 랜드마크 표시
    if result.multi_face_landmarks:
        for face_landmarks in result.multi_face_landmarks:
            # 얼굴 메쉬 랜드마크 그리기 (총 478개)
            mp_drawing.draw_landmarks(
                image=image,
                landmark_list=face_landmarks,
                # Face Mesh는 연결 정보(mp_face_mesh.FACEMESH_TESSELATION)와
                # 눈, 입술 등의 주요 연결 정보(mp_face_mesh.FACEMESH_CONTOURS)가 있습니다.
                connections=mp_face_mesh.FACEMESH_TESSELATION, 
                # 랜드마크 자체의 스타일
                landmark_drawing_spec=None,
                # 연결선의 스타일
                connection_drawing_spec=mp_styles.get_default_face_mesh_tesselation_style()
            )
            
            # 윤곽선(Contours)을 별도로 그릴 수 있습니다.
            mp_drawing.draw_landmarks(
                image=image,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_CONTOURS, 
                landmark_drawing_spec=None,
                connection_drawing_spec=mp_styles.get_default_face_mesh_contours_style()
            )

    # 화면 표시
    cv2.imshow('🧑‍💻 MediaPipe Face Mesh Detector', image)

    # ESC 키 (ASCII 27)로 종료
    if cv2.waitKey(5) & 0xFF == 27:
        print("👋 종료합니다.")
        break

# =========================================
# 🔚 종료 처리
# =========================================
cap.release()
cv2.destroyAllWindows()
