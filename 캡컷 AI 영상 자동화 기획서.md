# **캡컷 기반 AI 영상 제작 자동화 및 유료 구독 장벽 극복을 위한 무료 도구 전환 전략 기획서**

## **제1장: 2026년 AI 영상 제작 시장의 유료화 패러다임과 대응 기술의 필요성**

2026년 현재 생성형 인공지능(AI) 기술은 실험적 단계를 넘어 상용화의 정점에 도달했으나, 동시에 주요 서비스 플랫폼들의 급격한 수익화 정책으로 인해 개인 창작자와 소규모 콘텐츠 제작사들은 유료 구독 비용의 급증이라는 중대한 장벽에 직면하였다.1 특히 일론 머스크의 xAI가 제공하던 Grok Imagine은 초기 무제한 무료 정책을 철회하고 폐쇄적인 유료 모델로 전환되었으며, 구글의 혁신적인 이미지 리믹스 도구인 Whisk 역시 2026년 4월을 기점으로 서비스를 종료하고 유료화가 예정된 'Flow' 시스템으로 이전됨에 따라 기존의 무료 제작 워크플로우가 붕괴되는 결과를 초래하였다.2

영상 편집의 핵심 도구인 캡컷(CapCut) 또한 바이트댄스의 공격적인 AI 기능 추가와 동시에, 과거 무료로 제공되던 효과, 필터, 자동 자막 기능을 'Pro' 등급으로 격상시켜 내보내기(Export) 단계에서 결제를 강제하는 알고리즘을 강화하고 있다.4 이러한 상황에서 지속 가능한 콘텐츠 생산력을 확보하기 위해서는 유료 구독에 의존하지 않는 독립적인 기술적 대안의 확보가 필수적이다. 본 기획서는 캡컷의 시스템 내부 구조를 활용한 기술적 우회 방안과 함께 Grok, Whisk의 성능을 상회하는 무료 모델들을 결합하여, 기획부터 최종 렌더링까지 인간의 개입을 최소화한 즉시 실행 가능한 자동화 프로세스를 제안한다.

## **제2장: 캡컷(CapCut) 유료 장벽의 기술적 분석 및 무료 우회 방법론**

캡컷 PC 버전은 정교한 인터페이스와 강력한 AI 도구를 갖추고 있지만, 내보내기 단계에서 타임라인 내의 'Pro' 자산 존재 여부를 검사하여 프로세스를 차단한다.6 이를 극복하기 위해서는 캡컷의 내보내기 엔진을 통하지 않고 시스템이 미리 생성하는 임시 렌더링 파일에 접근하는 고도의 기술적 접근이 요구된다.

### **2.1 캡컷 무료 버전과 프로(Pro) 버전의 핵심 제약 사항 비교**

캡컷의 유료화 모델은 단순한 편의 기능을 넘어 해상도와 AI 처리 정밀도에서 명확한 차등을 두고 있다. 아래 표는 2026년 기준 두 버전의 주요 기술 명세를 비교한 것이다.

| 기술 범주 | 무료 버전 (Free) | 프로 버전 (Pro) |
| :---- | :---- | :---- |
| 최대 출력 해상도 | 1080p (FHD) 제한 4 | 4K 및 HDR 60fps 지원 4 |
| 워터마크 정책 | 엔딩 카드 수동 삭제 가능 4 | Pro 전용 템플릿 사용 시 자동 제거 7 |
| AI 자동 자막 | 기능 사용 가능하나 내보내기 제한 5 | 멀티 언어 인식 및 스타일 무제한 적용 7 |
| 오디오 처리 | 기본 볼륨 조절 및 음악 라이브러리 7 | AI 노이즈 제거 및 음성 복제 기술 7 |
| 시스템 자산 | 약 30%의 효과 및 필터 개방 4 | 15만 개 이상의 모든 효과 및 전환 활용 9 |

### **2.2 복합 클립(Compound Clip)과 사전 처리(Pre-process)를 활용한 우회 원리**

캡컷의 유료 자산 검증 시스템은 '내보내기' 버튼이 활성화되는 시점에 트리거된다. 그러나 사용자가 타임라인의 모든 클립을 선택(Ctrl+A)한 뒤 '복합 클립 만들기(Create compound clip)'를 실행하면, 캡컷은 편집의 매끄러움을 위해 해당 구간을 하나의 소스로 통합하여 내부적으로 임시 렌더링을 시도한다.10 이 과정에서 '사전 처리'를 실행하고 게이지가 100%에 도달할 때까지 대기하면, 사용자가 적용한 모든 유료 효과와 필터가 결합된 무결한 영상 데이터가 시스템 하드디스크의 특정 경로에 생성된다.6

### **2.3 모션 블러(Motion Blur) 캐시 파일을 통한 고화질 결과물 추출 기술**

단순 복합 클립 생성만으로 고화질 파일이 생성되지 않을 경우, '모션 블러' 효과를 강제로 주입하는 방식이 가장 확실한 해결책으로 제시된다.12 모션 블러를 활성화하고 흐림(Blur) 값을 최소 단위인 1로 설정하면, 캡컷 시스템은 각 프레임을 재구성하여 고해상도 캐시 파일을 생성하게 된다.12

이때 생성된 파일은 윈도우의 숨김 폴더 내에 저장되며, 정확한 접근 경로는 다음과 같다 12: C:\\Users\\\[사용자 계정명\]\\AppData\\Local\\CapCut\\User Data\\Cache\\MotionBlurCache

사용자는 해당 경로에서 가장 최근에 수정된 날짜와 가장 큰 파일 용량을 가진 파일을 식별한 뒤, 이를 안전한 폴더로 복사하여 확장자를 .mp4로 수동 변경함으로써 유료 결제 없이도 최종 결과물을 획득할 수 있다.6 이러한 방식은 캡컷 8.0.0 버전에서도 유효한 것으로 검증되었으며, 복합 클립 위에 다시 복합 클립을 씌우는 심화 방법을 통해 복잡한 효과 레이어도 완벽히 보존 가능하다.10

## **제3장: Grok 및 Whisk 유료화에 대응하는 무료 AI 에셋 생성 체계**

영상 제작의 원천 소스가 되는 대본과 이미지를 생성하던 Grok과 Whisk의 유료화는 자동화 파이프라인의 입력을 차단하는 심각한 문제다.1 이를 대체하기 위해 메타 AI(Meta AI)와 구글 제미나이(Google Gemini)의 무료 리소스를 전략적으로 재배치해야 한다.

### **3.1 메타 AI(Meta AI)의 멀티모달 통합 무료 활용 전략**

메타 AI는 2026년 현재 이미지와 영상 생성 기능을 모두 무료로 제공하는 가장 강력한 대체 수단이다.15 인스타그램과 페이스북의 소셜 데이터를 기반으로 학습되어 최신 트렌드를 반영한 시나리오 작성과 예술적 이미지를 생성하는 데 탁월하다.16

* **접속 및 계정 확보:** 한국 내 사용을 위해 Proton VPN과 같은 무료 VPN을 사용하여 메타 AI 접속 허용 국가로 서버를 설정해야 한다.15  
* **이미지 생성:** 1:1, 9:16, 16:9 등 다양한 종횡비를 지원하며, '리스타일(Restyle)' 기능을 통해 생성된 이미지의 화풍을 자유롭게 변경할 수 있다.15  
* **영상 변환:** 생성된 이미지를 '애니메이션화' 버튼 하나로 5초 분량의 영상으로 변환할 수 있으며, '애니메이션 연장' 기능을 통해 추가로 4초를 더 생성하여 총 9초 이상의 장면을 확보할 수 있다.15

### **3.2 구글 제미나이(Gemini) API 기반의 고확장성 자동화**

구글의 제미나이는 개발자용 API 무료 티어를 통해 대량의 콘텐츠를 자동으로 생산하는 데 최적화된 도구다.18 특히 Gemini 2.5 Flash-Lite 모델은 빠른 응답 속도와 높은 처리량을 제공한다.

| API 활용 모델 | 분당 요청수(RPM) | 일일 요청수(RPD) | 무료 티어 특징 |
| :---- | :---- | :---- | :---- |
| Gemini 2.5 Pro | 5 | 100 | 복잡한 추론 및 정교한 대본 작성에 적합 18 |
| Gemini 2.5 Flash | 10 | 500 | 일반적인 시나리오 및 프롬프트 생성 최적 18 |
| Gemini 2.5 Flash-Lite | 15 | 1,000 | 대량의 숏폼 텍스트 생성 및 자동화 특화 18 |

이러한 API는 구글 계정 인증만으로 하루 최대 1,000건의 요청을 무료로 처리할 수 있어, 수동으로 웹사이트를 방문할 필요 없이 파이썬(Python) 스크립트로 즉시 연동 가능한 강력한 이점이 있다.20

### **3.3 Whisk의 기술적 대안: ImageFX 및 오픈소스 Flux**

Whisk가 제공하던 이미지 리믹스 기능은 구글의 전용 이미지 생성 도구인 ImageFX를 통해 더 높은 퀄리티로 대체 가능하다.22 ImageFX는 Imagen 3 모델을 사용하여 텍스트 프롬프트에 대한 이해도가 매우 높으며, 특정 단어를 칩(Chip) 형태로 수정하여 이미지의 부분적 변화를 유도하는 데 최적화되어 있다.23 또한 완전한 자유도를 원할 경우 Hugging Face에서 제공하는 Flux 2 모델의 API를 활용하거나 고사양 GPU 환경에서 ComfyUI를 구동하여 저작권 및 비용 제약이 없는 무제한 이미지 생성을 구현할 수 있다.2

## **제4장: 비디오 모션 생성 및 고퀄리티 시각 효과의 무료 구현**

Grok Imagine의 핵심 기능이었던 비디오 생성 기능을 대체하기 위해 현재 시장에서 가장 높은 평가를 받는 무료/프리미엄 모델들의 크레딧 정책을 분석하고, 이를 자동화 워크플로우에 통합한다.

### **4.1 Kling AI 및 Luma Dream Machine의 매일 충전형 무료 크레딧 운용**

Kling AI는 인물 움직임의 사실성과 물리 엔진 구현에서 가장 앞선 모델 중 하나로, 매일 약 66개의 무료 크레딧을 제공하여 매일 6개 내외의 고품질 영상을 영구적으로 생성할 수 있다.26 Luma Dream Machine 역시 빠른 생성 속도와 함께 월별 무료 크레딧을 제공하여 긴급한 숏츠 제작에 유리하다.27

### **4.2 완 AI(Wan AI)의 오픈소스 모델을 활용한 물리 법칙 최적화**

최근 주목받는 완 AI는 130억 개의 파라미터를 보유한 대규모 모델로, 머리카락의 흩날림이나 물의 파동 등 미세한 물리적 움직임을 극사실적으로 묘사한다.29 이 모델은 오픈소스(Apache 2.0)로 공개되어 로컬 GPU(RTX 3090 이상 권장)에서 실행할 경우 비용 제한 없이 1080p 해상도의 영상을 무제한으로 생산할 수 있는 강력한 잠재력을 지닌다.26

## **제5장: 자막 및 오디오 처리의 자동화 및 캡컷 연동 기술**

영상 편집에서 가장 많은 시간이 소요되는 자막 작업과 목소리 입히기 작업은 캡컷의 유료 기능을 사용하지 않고도 외부 도구를 통해 완전 자동화가 가능하다.7

### **5.1 Vrew 데스크톱 버전을 활용한 자막 생성 및 캡컷 임베딩**

Vrew는 2026년 7월 모바일 서비스는 종료하지만, 강력한 자막 자동 생성 기능을 갖춘 PC 버전은 유지된다.30 Vrew를 통해 영상의 음성을 분석하여 생성된 자막은 .srt 또는 .txt 파일로 내보낼 수 있으며, 이를 캡컷의 '자막 불러오기' 기능을 통해 타임라인에 배치하면 캡컷 내의 유료 자동 자막 기능을 대체할 수 있다.31

### **5.2 ElevenLabs와 Edge TTS를 활용한 고지능 오디오 합성**

가장 인간의 감정과 유사한 음성을 생성하는 ElevenLabs는 무료 티어에서 월별 일정 글자 수를 제공하며, 이를 초과할 경우 마이크로소프트의 Edge TTS API를 활용하여 완전 무료로 무제한 오디오 소스를 확보할 수 있다.15 생성된 오디오는 캡컷의 오디오 트랙에 자동으로 배치되도록 자동화 스크립트로 구현 가능하다.34

## **제6장: 클로드 코드(Claude Code)와 CapCutAPI를 활용한 전과정 자동화 아키텍처**

개별적인 무료 도구들을 하나로 묶어 '주제 입력만으로 영상이 제작되는' 에이전틱 자동화 시스템을 구축하는 것이 본 기획의 최종 목적이다.36 이를 위해 앤스로픽(Anthropic)의 클로드 코드와 오픈소스 캡컷 API를 결합한다.

### **6.1 클로드 코드(Claude Code) 기반의 에이전틱 제어 시스템**

클로드 코드는 단순히 코드를 짜는 것을 넘어 로컬 시스템의 쉘 명령을 실행하고 파일을 직접 편집하는 에이전틱 AI 도구이다.37

* **Plan Mode 활용:** 클로드 코드의 플랜 모드를 통해 대본 생성, 이미지 검색, 비디오 합성 등의 전체 제작 일정을 스스로 수립하도록 명령한다.37  
* **Model Context Protocol(MCP) 연동:** MCP를 통해 클로드 코드를 로컬에 설치된 캡컷의 내부 데이터베이스 및 외부 이미지 검색 API(Pexels, Unsplash)와 연결한다.40

### **6.2 CapCutAPI를 통한 비가시적 초안(Draft) 조작 기술**

GitHub의 ashreo/CapCutAPI 및 sun-guannan/VectCutAPI 프로젝트는 캡컷 프로젝트 파일(draft\_content.json)을 직접 파싱하고 수정할 수 있는 인터페이스를 제공한다.42

| 주요 자동화 API 엔드포인트 | 기술적 역할 및 파라미터 |
| :---- | :---- |
| POST /create\_draft | 9:16 또는 16:9 비율의 신규 프로젝트 폴더 생성 34 |
| POST /add\_video | video\_url, start/end 타임을 지정하여 타임라인에 자동 배치 34 |
| POST /add\_text | 폰트 스타일, 색상, 위치 값을 포함하여 타이틀 및 자막 삽입 34 |
| POST /add\_effect | 특정 클립에 Pro 전용 효과 아이디를 강제로 매핑 34 |
| POST /save\_draft | dfd\_ 접두사가 붙은 초안 폴더를 캡컷 작업 디렉토리로 이동 35 |

이 API는 별도의 캡컷 유료 구독이 필요하지 않으며, 로컬에 설치된 무료 캡컷 프로그램의 초안 경로만 지정하면 즉시 작동한다.42

## **제7장: 즉시 실행 가능한 캡컷 제작 자동화 프로세스 단계별 가이드**

본 섹션에서는 상기 분석된 기술들을 종합하여 사용자가 즉시 적용할 수 있는 단계별 워크플로우를 제시한다.

### **7.1 단계 1: 환경 구성 및 API 키 발급**

* **Python 3.10+ 설치:** 자동화 스크립트 실행을 위한 기본 환경을 구축한다.35  
* **Gemini API Key 획득:** Google AI Studio에서 무료 API 키를 발급받아 대본 생성용으로 등록한다.21  
* **CapCutAPI 설치:** git clone https://github.com/sun-guannan/CapCutAPI.git 명령어를 통해 로컬 서버를 구동한다.35

### **7.2 단계 2: 대본 및 멀티미디어 에셋 자동 생성**

* **클로드 코드 실행:** claude CLI를 실행하고 "Gemini API를 사용하여 '최신 기술 뉴스'를 주제로 한 60초 숏츠 대본을 작성하고, 각 장면에 어울리는 이미지 프롬프트를 메타 AI 규격에 맞게 추출해줘"라고 요청한다.43  
* **에셋 수집:** 생성된 프롬프트를 기반으로 메타 AI 또는 Kling AI를 통해 비디오 클립을 수집한다. 이 과정은 클로드 코드가 직접 브라우저 자동화 도구(Playwright 등)를 사용하여 수행하도록 설정 가능하다.37

### **7.3 단계 3: 캡컷 프로젝트 자동 구성 및 렌더링**

* **초안 생성 스크립트 실행:** 수집된 비디오, 오디오, 자막 파일을 CapCutAPI의 /add\_video, /add\_subtitle 엔드포인트로 전송하여 캡컷 초안 파일을 자동으로 완성한다.34  
* **유료 효과 적용:** 캡컷 프로그램 내에서 원하는 Pro 효과를 적용하거나, API를 통해 Pro 자산 ID를 강제로 삽입한다.34

### **7.4 단계 4: 복합 클립 우회를 통한 무료 내보내기**

* **캡컷 로드:** 생성된 초안 폴더를 캡컷에서 열고 전체 선택(Ctrl+A) 후 복합 클립으로 만든다.6  
* **캐시 추출:** 모션 블러 사전 처리를 실행한 후 앞서 설명한 AppData 캐시 경로에서 최종 영상 파일을 가로챈다.12

## **제8장: 경제성 및 생산성 기대효과 분석**

본 자동화 프로세스를 도입할 경우, 기존의 유료 도구 구독 방식과 비교하여 다음과 같은 월별 비용 절감 효과가 발생한다.

| 항목 | 기존 유료 구독 방식 (월 비용) | 제안된 무료 자동화 방식 (월 비용) |
| :---- | :---- | :---- |
| 캡컷 프로 (Pro) | $19.99 7 | $0 (캐시 추출 기법) |
| Grok (X Premium) | $16.00 \~ $22.00 | $0 (Gemini API & Meta AI) |
| 비디오 AI (Runway 등) | $15.00 \~ $95.00 | $0 (Kling/Luma 무료 크레딧) |
| **합계** | **약 $50.99 이상** | **$0** |

시간적 측면에서도 수동 편집 시 영상 1건당 평균 2\~3시간이 소요되던 작업이, 클로드 코드와 API 연동을 통한 자동화 구축 시 시스템 실행 시간 제외 약 10\~15분 내외로 단축되어 약 10배 이상의 생산성 향상을 기대할 수 있다.36

## **제9장: 기술적 한계점 및 향후 대응 전략**

제안된 워크플로우는 현재 캡컷과 AI 모델들의 정책을 바탕으로 설계되었으나, 다음과 같은 잠재적 위험 요소가 존재한다.

* **캐시 경로 및 우회 차단:** 바이트댄스가 향후 업데이트를 통해 캐시 파일의 암호화나 모션 블러 렌더링 방식을 변경할 수 있다.10 이에 대응하기 위해 FFmpeg 기반의 로컬 렌더링 엔진(MoviePy)으로의 전환 계획을 병행 수립해야 한다.45  
* **API 무료 티어 축소:** 구글이나 메타의 무료 정책이 축소될 경우, 오픈소스 모델(Llama 3.1, Flux 2)의 로컬 호스팅을 통해 완전한 기술적 독립을 달성하는 것이 장기적인 대안이 될 것이다.25  
* **AI 생성물 저작권 및 윤리 이슈:** 자동화된 대량 생산 콘텐츠는 유튜브 등 플랫폼의 '양산형 콘텐츠' 필터링에 걸릴 수 있으므로, 최종 단계에서 인간의 창의적인 검수 과정을 5% 정도 결합하는 '휴먼-인-더-루프(Human-in-the-loop)' 전략이 권장된다.36

## **제10장: 결론 및 실행 제언**

본 보고서에서 제안한 캡컷 영상 제작 자동화 및 무료화 전환 전략은 단순한 비용 절감을 넘어, 2026년의 엄격해진 AI 유료화 생태계에서 창작자의 자유를 보장하는 기술적 선언이다. 캡컷의 복합 클립 캐시 추출 기술은 플랫폼의 과도한 결제 유도를 무력화하는 효과적인 수단이며, 클로드 코드와 MCP를 기반으로 한 에이전틱 워크플로우는 개인을 1인 미디어 기업으로 격상시킬 수 있는 강력한 무기가 된다.13

기획된 프로세스를 즉시 실행하기 위해서는 우선적으로 캡컷 PC 버전과 Python 개발 환경을 구축하고, 제미나이 API와 메타 AI를 통한 데이터 수집 자동화 단계부터 착수할 것을 권고한다. 기술적 변화에 민감하게 반응하며 로컬 서버 기반의 오픈소스 모델 활용 능력을 점진적으로 키워나간다면, 구독 경제의 종속성에서 벗어나 진정한 디지털 주권을 확보한 지속 가능한 콘텐츠 제작 환경을 구축할 수 있을 것으로 확신한다.

#### **참고 자료**

1. The End of Free Grok: Switch to These Top FREE AI Video Gens NOW, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=hVGQjcIFmJQ](https://www.youtube.com/watch?v=hVGQjcIFmJQ)  
2. Free Grok Image & Video Alternatives (2026) \- Tested & Working \- Reddit, 4월 8, 2026에 액세스, [https://www.reddit.com/r/grok/comments/1s3dwn5/free\_grok\_image\_video\_alternatives\_2026\_tested/](https://www.reddit.com/r/grok/comments/1s3dwn5/free_grok_image_video_alternatives_2026_tested/)  
3. Whisk 자동화 종료 → Flow로 이전합니다 | 더 강력해진 기능 \+ 유료 전환 안내 \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=zT\_zIj8YR2E](https://www.youtube.com/watch?v=zT_zIj8YR2E)  
4. CapCut Pricing: Pro vs Free Full Comparison in 2026? \- Agency Handy, 4월 8, 2026에 액세스, [https://www.agencyhandy.com/capcut-pricing/](https://www.agencyhandy.com/capcut-pricing/)  
5. CapCut APK Download Latest Version Full Unlocked: Safe & Fast Installation Guide, 4월 8, 2026에 액세스, [https://www.capcut.com/resource/download-capcut-pro-apk](https://www.capcut.com/resource/download-capcut-pro-apk)  
6. Free | Use CapCut pro features at 0 | bypassing pro/paid subscription \#capcut \#capcutpc \#capcutpro \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=GgHzX1Eq3hA](https://www.youtube.com/watch?v=GgHzX1Eq3hA)  
7. CapCut Pricing 2026: Free, Standard & Pro Breakdown \- GamsGo, 4월 8, 2026에 액세스, [https://www.gamsgo.com/blog/capcut-pricing](https://www.gamsgo.com/blog/capcut-pricing)  
8. 7 AI Tools That Replaced My $2000/Month Software Stack | by Evren Yucebas \- Medium, 4월 8, 2026에 액세스, [https://medium.com/@evrenyucebas/7-ai-tools-that-replaced-my-2-000-month-software-stack-8a7eda53f6eb](https://medium.com/@evrenyucebas/7-ai-tools-that-replaced-my-2-000-month-software-stack-8a7eda53f6eb)  
9. vrew 자막 자동 생성 프로그램 사용 법(2026년 최신) \- 원더쉐어 필모라, 4월 8, 2026에 액세스, [https://filmora.wondershare.kr/subtitle-editing/vrew-ai-subitle.html](https://filmora.wondershare.kr/subtitle-editing/vrew-ai-subitle.html)  
10. CapCut Free to Use 2026 01 16 CapCut Version 8 0 0 ... \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=yR9-30Rowjo](https://www.youtube.com/watch?v=yR9-30Rowjo)  
11. PC에서 캡컷 P.R.O 효과를 무료로 사용하는 방법을 찾았어요\!\!\! : r/CapCut \- Reddit, 4월 8, 2026에 액세스, [https://www.reddit.com/r/CapCut/comments/1n1ah6h/i\_found\_a\_way\_to\_use\_and\_capcut\_pro\_effects\_for/?tl=ko](https://www.reddit.com/r/CapCut/comments/1n1ah6h/i_found_a_way_to_use_and_capcut_pro_effects_for/?tl=ko)  
12. How to BYPASS Capcut Pro (PC & Mobile) \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=tyfSvHkQLCo](https://www.youtube.com/watch?v=tyfSvHkQLCo)  
13. \[December 13, 2025 Latest Version\] CapCut Free Usage ... \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=J2TvWw0FG0w](https://www.youtube.com/watch?v=J2TvWw0FG0w)  
14. Use CapCut Pro for FREE on Windows 10/11 (2026 Trick) \- No Hack Required\! \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=QOPmfOQ9x9g](https://www.youtube.com/watch?v=QOPmfOQ9x9g)  
15. Grok AI Free Ends | Switching to 'This' for Free Image & Video Generation in 2026 \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=I-UOf9pypIk](https://www.youtube.com/watch?v=I-UOf9pypIk)  
16. 2025년 11가지 Grok AI 대안 및 경쟁사 \- ClickUp, 4월 8, 2026에 액세스, [https://clickup.com/ko/blog/419357/grok-ai-alternatives](https://clickup.com/ko/blog/419357/grok-ai-alternatives)  
17. 11 Grok AI Alternatives and Competitors in 2026 (Free & Paid) \- ClickUp, 4월 8, 2026에 액세스, [https://clickup.com/blog/grok-ai-alternatives/](https://clickup.com/blog/grok-ai-alternatives/)  
18. Gemini API Free Tier: Complete Guide to Rate Limits, Models & Getting Started (2026), 4월 8, 2026에 액세스, [https://yingtu.ai/en/blog/gemini-api-free-tier](https://yingtu.ai/en/blog/gemini-api-free-tier)  
19. Gemini CLI: Quotas and pricing, 4월 8, 2026에 액세스, [https://geminicli.com/docs/resources/quota-and-pricing/](https://geminicli.com/docs/resources/quota-and-pricing/)  
20. 4월 8, 2026에 액세스, [https://cloud.google.com/use-cases/free-ai-tools\#:\~:text=Free%20offer%20details-,The%20free%20tier%20offers%20a%20generous%20starting%20point%2C%20including%20up,of%2010%20requests%20per%20minute.](https://cloud.google.com/use-cases/free-ai-tools#:~:text=Free%20offer%20details-,The%20free%20tier%20offers%20a%20generous%20starting%20point%2C%20including%20up,of%2010%20requests%20per%20minute.)  
21. 10+ Free AI tools for 2026 | Google Cloud, 4월 8, 2026에 액세스, [https://cloud.google.com/use-cases/free-ai-tools](https://cloud.google.com/use-cases/free-ai-tools)  
22. 잠깐\! 유료 결제 하지마세요. 무료 AI 툴의 최상의 조합 공개: 구글 ImageFX \+ Whisk 실무 워크플로우 \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=jXtUH2A8b5s](https://www.youtube.com/watch?v=jXtUH2A8b5s)  
23. 텍스트 없이 이미지만으로 만드는 AI 아트, 구글 Whisk \- 디지털새싹, 4월 8, 2026에 액세스, [https://www.xn--2z1bz5tdvbiwlf4j.com/132](https://www.xn--2z1bz5tdvbiwlf4j.com/132)  
24. 프롬프트 없이 사진만으로 AI 이미지 생성…구글, AI 도구 '위스크' 출시 \- AI포스트(AIPOST), 4월 8, 2026에 액세스, [https://www.aipostkorea.com/news/articleView.html?idxno=5305](https://www.aipostkorea.com/news/articleView.html?idxno=5305)  
25. Free Alternatives 2 Grok \- Reddit, 4월 8, 2026에 액세스, [https://www.reddit.com/r/grok/comments/1ryan3p/free\_alternatives\_2\_grok/](https://www.reddit.com/r/grok/comments/1ryan3p/free_alternatives_2_grok/)  
26. The 39 Best Free AI Tools in 2026: A Complete Guide | DataCamp, 4월 8, 2026에 액세스, [https://www.datacamp.com/blog/free-ai-tools](https://www.datacamp.com/blog/free-ai-tools)  
27. The Best AI Video Generators in 2026: Tested, Reviewed & Ranked | AIxploria, 4월 8, 2026에 액세스, [https://www.aixploria.com/en/category/video-generators/](https://www.aixploria.com/en/category/video-generators/)  
28. Free Grok Alternatives For Image & Video Generation (2026), 4월 8, 2026에 액세스, [https://alloypress.com/alternatives/free-grok-image-and-video-generation](https://alloypress.com/alternatives/free-grok-image-and-video-generation)  
29. 그록 AI 무료 플랜 끝났습니다. 아직도 방황하세요? 2026년 최고의 무료 무제한 AI 영상 툴 9개 추천드립니다 (신용 카드 필요 X) \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=4jPmPKVbm8A](https://www.youtube.com/watch?v=4jPmPKVbm8A)  
30. ‎Vrew 브루 앱 \- App Store, 4월 8, 2026에 액세스, [https://apps.apple.com/us/app/vrew/id1477811799?l=ko\&ls=1\&fbclid=IwAR3aNpx7KJfhF5afP0OScoKVGNNt538j1bxAaKUQ7iK0LPiBm42JVgY0UXM](https://apps.apple.com/us/app/vrew/id1477811799?l=ko&ls=1&fbclid=IwAR3aNpx7KJfhF5afP0OScoKVGNNt538j1bxAaKUQ7iK0LPiBm42JVgY0UXM)  
31. 동영상 자동 자막 생성, AI로 쉽고 빠르게 | AI 영상 편집 프로그램 브루 Vrew, 4월 8, 2026에 액세스, [https://vrew.ai/ko/feature/ai-video-subtitle](https://vrew.ai/ko/feature/ai-video-subtitle)  
32. AI기반 영상편집 자막 브루(Vrew), GAI \+ 동영상 편집 그 이상의 캡컷(CapCut) \- Ongolzin TV, 4월 8, 2026에 액세스, [https://oztv.tistory.com/599](https://oztv.tistory.com/599)  
33. 연휴 동안 3일 만에 Claude Code를 사용해서 완전 자동화된 비디오 생성 파이프라인을 만들었어\!\! : r/ClaudeAI \- Reddit, 4월 8, 2026에 액세스, [https://www.reddit.com/r/ClaudeAI/comments/1q1cexp/i\_built\_an\_entire\_automated\_video\_generation/?tl=ko](https://www.reddit.com/r/ClaudeAI/comments/1q1cexp/i_built_an_entire_automated_video_generation/?tl=ko)  
34. renqingfei/CapCutAPI: Open CapCut API. \- GitHub, 4월 8, 2026에 액세스, [https://github.com/renqingfei/CapCutAPI](https://github.com/renqingfei/CapCutAPI)  
35. sun-guannan/VectCutAPI: Open Cut API. \- GitHub, 4월 8, 2026에 액세스, [https://github.com/sun-guannan/VectCutAPI](https://github.com/sun-guannan/VectCutAPI)  
36. 제발 수동으로 뽑지 마세요\! AI 이미지·영상 자동 생성+저장 한 방에 끝내기 (100% 무료), 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=ZPx3Kn-SDck](https://www.youtube.com/watch?v=ZPx3Kn-SDck)  
37. Claude Code CLI: The Complete Guide \- Blake Crosley, 4월 8, 2026에 액세스, [https://blakecrosley.com/guides/claude-code](https://blakecrosley.com/guides/claude-code)  
38. hooks를 사용하여 워크플로우 자동화 \- Claude Code Docs, 4월 8, 2026에 액세스, [https://code.claude.com/docs/ko/hooks-guide](https://code.claude.com/docs/ko/hooks-guide)  
39. Claude Code 모범 사례, 4월 8, 2026에 액세스, [https://code.claude.com/docs/ko/best-practices](https://code.claude.com/docs/ko/best-practices)  
40. Claude MCP Integration: How to Connect Claude Code to Tools via MCP \- ThoughtMinds, 4월 8, 2026에 액세스, [https://thoughtminds.ai/blog/claude-mcp-integration-how-to-connect-claude-code-to-tools-via-mcp](https://thoughtminds.ai/blog/claude-mcp-integration-how-to-connect-claude-code-to-tools-via-mcp)  
41. VectCutAPI/vectcut-skill/README\_EN.md at main \- GitHub, 4월 8, 2026에 액세스, [https://github.com/sun-guannan/VectCutAPI/blob/main/vectcut-skill/README\_EN.md](https://github.com/sun-guannan/VectCutAPI/blob/main/vectcut-skill/README_EN.md)  
42. ashreo/CapCutAPI: Open CapCut API. \- GitHub, 4월 8, 2026에 액세스, [https://github.com/ashreo/CapCutAPI](https://github.com/ashreo/CapCutAPI)  
43. \[무편집\] 클로드 코드로 1시간 만에 "숏츠" 생성기 만드는법 \- YouTube, 4월 8, 2026에 액세스, [https://www.youtube.com/watch?v=EUi09O\_b7so](https://www.youtube.com/watch?v=EUi09O_b7so)  
44. VS Code에서 Claude Code 사용하기, 4월 8, 2026에 액세스, [https://code.claude.com/docs/ko/vs-code](https://code.claude.com/docs/ko/vs-code)  
45. Github—CapCut Pro For PC Latest Version Free? \[2026\], 4월 8, 2026에 액세스, [https://github.com/capcut-key](https://github.com/capcut-key)