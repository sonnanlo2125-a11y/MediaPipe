🚀 MediaPipe 컴퓨터 비전 프로젝트: 손, 얼굴 및 배경 분리

이 프로젝트는 Google의 MediaPipe 라이브러리를 사용하여 다양한 비디오 소스(로컬 파일, YouTube 스트림)에서 실시간으로 손 랜드마크, 얼굴 메쉬, 그리고 셀피 배경 분리 기능을 구현하는 파이썬 스크립트 모음입니다.

📁 프로젝트 파일 구성 및 기능 요약

파일 이름

주요 기능

지원 소스

hand_detector.py

MP4 파일에서 손 랜드마크 감지 및 표시

로컬 파일 (hand.mp4)

face_detector.py

MP4 파일에서 얼굴 메쉬(Mesh) 감지 및 표시

로컬 파일 (face.mp4)

selfie_segmentation_detector.py

셀피 세그멘테이션 (배경 블러 처리)

로컬 파일 (face.mp4) 또는 웹캠

hand_detector_youtube.py

YouTube 스트림에서 손 랜드마크 감지

YouTube URL

🛠️ 환경 설정 (필수)

1. 가상 환경 활성화

프로젝트 폴더 내에서 터미널을 열고 가상 환경을 활성화합니다.

.\.venv\Scripts\activate


[참고] PowerShell 오류: 만약 스크립트 실행 오류(PSSecurityException)가 발생하면, 다음 명령어로 현재 세션의 실행 정책을 임시로 변경해야 합니다.
Set-ExecutionPolicy RemoteSigned -Scope Process

2. 라이브러리 설치

가상 환경이 활성화된 상태에서, 모든 스크립트 실행에 필요한 라이브러리들을 설치합니다.

pip install mediapipe opencv-python numpy yt-dlp


**yt-dlp**는 YouTube 스트리밍 기능(hand_detector_youtube.py)을 위해 필요합니다.

▶️ 스크립트 실행 방법

모든 스크립트는 가상 환경이 활성화된 상태에서 실행해야 합니다.

1. 로컬 파일 감지 및 처리

로컬 MP4 파일(예: hand.mp4 또는 face.mp4)을 사용하여 기능을 실행합니다.

# 손 감지
python hand_detector.py

# 얼굴 메쉬 감지
python face_detector.py

# 셀피 세그멘테이션 (배경 블러)
python selfie_segmentation_detector.py


2. YouTube 스트리밍 감지

hand_detector_youtube.py 파일을 열어 youtube_url 변수를 원하는 영상 링크로 변경한 후 실행합니다.

python hand_detector_youtube.py


🛑 종료 방법

OpenCV 창이 활성화된 상태에서 키보드의 ESC 키를 누르면 모든 스크립트가 안전하게 종료됩니다.
