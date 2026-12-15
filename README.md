# Autonomous Voice AI Testing & Evaluation Platform

An automated testing and evaluation platform designed to test AI voice agents through realistic audio-based interactions.

This project aims to simulate human callers, evaluate AI receptionist responses, measure system performance, and generate structured testing results.

The initial Proof of Concept (POC) focuses on black-box testing of the AgentiX VoiceOps AI receptionist through real-time audio communication.

## Project Objective

The goal is to build an autonomous QA system that can interact with an existing voice AI agent, simulate different customer behaviors, analyze conversations, and evaluate the agent's performance.

Unlike a traditional voice assistant, this project focuses on **testing, quality assurance, and performance evaluation of voice AI systems**.

## Key Features (Planned)

- AI-powered customer conversation simulation.
- Real-time audio communication through WebRTC.
- Speech-to-Text (STT) processing.
- LLM-powered customer behavior simulation.
- Text-to-Speech (TTS) audio generation.
- Automated conversation testing.
- Audio recording and evidence collection.
- Response and latency analysis.
- LLM-based evaluation with PASS, FAIL, and INCONCLUSIVE results.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| FastAPI | Backend API |
| WebRTC / aiortc | Real-time audio communication |
| Deepgram | Speech-to-Text and Text-to-Speech |
| Groq | LLM-powered conversation simulation |
| PyAV / OpenCV | Audio and media processing |
| Pytest | Automated testing |
| SQLite | Local test evidence and results |

## Testing Scenarios

The platform is designed to evaluate voice agents across six core scenarios:

1. **Normal Conversation:** Tests regular customer interactions.
2. **Background Noise:** Evaluates speech recognition in noisy environments.
3. **Fast and Slow Speech:** Tests different speaking speeds.
4. **Difficult Customer:** Simulates challenging customer interactions.
5. **Context Retention:** Checks whether the agent remembers previous conversation details.
6. **Factual Accuracy:** Evaluates the accuracy and relevance of responses.

## Current Development Progress

### Completed Work

- [x] Initial project setup and architecture planning.
- [x] Python development environment setup.
- [x] FastAPI application foundation.
- [x] Health-check endpoint implementation.
- [x] Basic health-check test using Pytest.
- [x] Audio recording and processing scripts.
- [x] Audio chunking and format conversion utilities.
- [x] Audio resampling functionality.
- [x] Microphone testing and error-handling utilities.
- [x] Initial audio analysis groundwork.

### In Progress / Remaining Work

- [ ] Complete WebRTC communication with the target voice AI system.
- [ ] Integrate Deepgram Speech-to-Text.
- [ ] Integrate Groq-powered customer simulation.
- [ ] Integrate Deepgram Text-to-Speech.
- [ ] Build the complete autonomous conversation simulator.
- [ ] Implement all six testing scenarios.
- [ ] Add conversation transcription and evidence management.
- [ ] Implement response latency measurement.
- [ ] Build the LLM-based evaluation engine.
- [ ] Generate structured PASS / FAIL / INCONCLUSIVE reports.
- [ ] Complete end-to-end testing and validation.

## Evaluation Framework

The planned evaluation engine will assess:

- Response accuracy.
- Context retention.
- Speech recognition quality.
- Conversation flow.
- Response latency.
- Overall interaction quality.

Each test will produce a structured evaluation result with supporting evidence.

## Project Status

**Development Stage: Proof of Concept (POC)**

The initial backend and audio-processing foundations have been implemented. The project is currently progressing toward real-time voice integration and automated evaluation.

The complete end-to-end testing pipeline is not yet finalized.

## Future Improvements

- Web-based testing dashboard.
- Test history and analytics.
- Configurable test scenarios.
- Automated regression testing.
- Docker-based deployment.
- CI/CD integration.

## Author

**Malaika Tariq**

AI Engineer | AI Automation | Voice AI | Machine Learning

GitHub: https://github.com/Malaikatariq14

LinkedIn: https://linkedin.com/in/malaika-tariq-81b680306
