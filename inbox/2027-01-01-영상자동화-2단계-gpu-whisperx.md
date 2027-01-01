# 영상 제작 자동화 2단계: GPU + WhisperX 정렬 + 실제 음성 테스트 (오뚝이 → Claude Code)

1단계 결과에서 남은 세 가지를 마저 확인하는 단계예요.
- 1단계 테스트는 CPU 모드였고, GPU용 PyTorch가 다운로드 중이었어요.
- 테스트 음성이 실제 나레이션이 아닌 대체 음성이었어요.
- WhisperX 본체(정렬 모델 wav2vec2) 설치 여부가 확실하지 않았어요.

## 할 일

1. **GPU 마무리**
   - `C:\Users\Administrator\video-automation\venv` 환경에서 PyTorch가 CUDA를 인식하는지 확인해 주세요 (`torch.cuda.is_available()` 가 True인지, GPU 이름이 뜨는지).
   - 아직 CPU 버전이면 CUDA 11.8용 PyTorch로 교체 설치해 주세요.

2. **WhisperX 본체 확인**
   - whisperx 패키지가 설치돼 있는지 확인하고, 없으면 설치해 주세요.
   - 정렬(alignment) 모델 로드까지 되는지도 확인해 주세요.

3. **실제 음성 테스트**
   - 테스트 음성으로 PC에 있는 실제 나레이션/음성 파일을 써 주세요. ai-workbox 저장소나 PC에서 찾을 수 있는 mp3/wav 중 30초~1분 분량을 골라 주세요. 마땅한 파일이 없으면, 결과에 "실제 음성 파일 없음"이라고 적고 3번은 건너뛰어 주세요.
   - WhisperX를 **GPU로** 돌려 전사 + 정렬을 하고, 단어 타임스탬프가 포함된 SRT 파일을 만들어 주세요.
   - SRT 파일을 `shared/`에 넣어 push 해 주세요 (파일명: `stage2-test.srt`).

4. **결과 보고**
   - `outbox/2027-01-01-영상자동화-2단계-결과.md`에 아래를 적어 주세요.
     - GPU 인식 여부와 전사 실행 시간 (GPU 기준)
     - WhisperX 정렬 성공 여부
     - 사용한 테스트 파일 이름과 길이, 전사 결과 일부
     - 실패한 항목이 있으면 오류 내용 그대로
     - 마지막 줄에 "2단계 완료" 또는 "2단계 일부 실패: (항목)"

## 끝나면

- 결과 파일과 SRT 파일을 commit하고 push 하세요. 커밋 메시지: `workbox: 영상자동화 2단계 결과`
- 이 지시 파일은 `inbox/done/`으로 옮겨 주세요.
