# Development Setup Guide

## Environment Setup

### Prerequisites
- Python 3.8+ installed
- pip package manager

### Virtual Environment Setup

1. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   ```

2. **Activate virtual environment:**
   ```bash
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Demo

1. **Ensure virtual environment is activated:**
   ```bash
   source venv/bin/activate
   ```

2. **Run the stock ticker demo:**
   ```bash
   python main.py
   ```

3. **Stop the demo:**
   - Press `Ctrl+C` to gracefully stop the simulation

### Project Structure

```
demo-project/
├── main.py          # Main demo orchestrator
├── stock.py         # Stock class (Subject implementation)
├── observers.py     # Observer classes (LoggerAgent, TraderAgent, GraphAgent)
├── requirements.txt # Python dependencies
├── dev_setup.md     # This file
└── venv/           # Virtual environment (created automatically)
```

### Development Notes

- Always work within the activated virtual environment
- The demo runs for 10-15 minutes by default
- Use `Ctrl+C` to stop the simulation gracefully
- Check `requirements.txt` for any additional dependencies needed