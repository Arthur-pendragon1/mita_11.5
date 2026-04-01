# MITA 11.5 - AI Assistant with Server Patrol

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

MITA is an Indonesian AI assistant with voice interaction, animated UI, and **server security patrol** capabilities. Built with Python, it can monitor system health, detect security issues, and provide real-time responses.

## ✨ Key Features

### 🤖 AI Interaction
- Voice recognition and text-to-speech (TTS)
- Natural language processing for conversations
- Wikipedia integration for information queries

### 🎨 Animated UI
- Pygame-based interface with character animations
- Real-time state changes (idle, think, talk, blink)

### 🛡️ Server Patrol (New Feature!)
**⚠️ Note: This feature is still in development and may require adjustments for production use.**

- **Real-time monitoring**: CPU, memory, disk usage, network connections
- **Security checks**: Authentication failures, open ports, suspicious connections
- **Automated patrol**: Configurable intervals with logging
- **IP blocking**: Firewall integration (iptables) for threat response
- **Detailed reports**: Summary and full diagnostic information

## 🚀 Installation

### Prerequisites
- Python 3.8+
- Linux (recommended for full security features)
- Microphone and speakers for voice features

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/mita_11.5.git
   cd mita_11.5
   ```

2. Create virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install SpeechRecognition psutil wikipedia gTTS pygame
   ```

## 🎯 Usage

### Basic Run
```bash
python3 run_mita.py
```

### Voice Commands Examples
- "Halo" → Greeting response
- "Jam berapa" → Current time
- "Cari Python" → Wikipedia search
- "Fitur apa saja" → List capabilities
- "Patroli server" → Security summary
- "Patroli server detail" → Full security report
- "Blokir IP 192.168.1.1" → Block IP address
- "Patroli setiap 10 menit" → Set patrol interval

### Server Patrol Details
The patrol feature monitors:
- System resources (CPU <80%, Memory <90%, Disk <95%)
- Network activity (connections <50 threshold)
- Authentication logs (/var/log/auth.log)
- Generates alerts for anomalies

**⚠️ Security Note**: Patrol thresholds are basic and may need customization for your environment. The IP blocking feature requires sudo privileges and iptables.

## 📁 Project Structure

```
mita_11.5/
├── run_mita.py          # Main entry point
├── mita_brain.py        # AI processing and intents
├── mita_voice.py        # Text-to-speech and audio
├── mita_ui.py          # Pygame interface and animations
├── mita_listen.py      # Speech recognition
├── mita_camera.py      # Camera integration (future)
├── mita_guard.py       # Server security monitoring
├── assets/             # UI animation images
├── README.md           # This file
├── LICENSE             # MIT License
└── SECURITY.md         # Security policy
```

## 🔧 Configuration

### Patrol Settings
Modify thresholds in `mita_guard.py`:
```python
cpu_ok = cpu < 80      # CPU usage threshold
mem_ok = mem.percent < 90  # Memory usage threshold
disk_ok = disk.percent < 95 # Disk usage threshold
net_ok = len(est) < 50     # Network connections threshold
```

### Voice Settings
Adjust in `mita_voice.py` and `mita_listen.py` for different languages or devices.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request

## 📝 Known Issues & TODO

### Server Patrol Feature
- **Status**: Functional but requires environment-specific tuning
- **TODO**:
  - Add configurable thresholds via config file
  - Implement email/SMS notifications for alerts
  - Add more security checks (file integrity, process monitoring)
  - Cross-platform support (currently Linux-focused)
  - Machine learning for anomaly detection

### General Improvements
- Add conversation history/memory
- Improve NLP with more intent recognition
- Add web interface option
- Docker containerization

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with Python libraries: SpeechRecognition, psutil, wikipedia, gTTS, pygame
- Inspired by various AI assistant projects
- Special thanks to the open-source community

## 📞 Support

For questions or issues:
1. Check the [Issues](https://github.com/yourusername/mita_11.5/issues) page
2. Read the SECURITY.md for security-related concerns
3. Create a new issue with detailed information

---

**Version**: 11.5
**Last Updated**: April 2026
**Author**: Rifqi (via AI assistance)</content>
<parameter name="filePath">/home/sunsal/Documents/projek py/mita_v11/README.md