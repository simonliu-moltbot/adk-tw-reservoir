# ADK TW Reservoir Agent (台灣水庫小幫手)

Check real-time reservoir data in Taiwan using Google ADK.
本工具使用 Google ADK 透過 Open Data 查詢台灣各大水庫即時蓄水量。

## Features (功能)
- 🌊 List all major reservoirs (列出全台主要水庫)
- 📊 Check specific reservoir details (查詢特定水庫詳細資料)
- ⚠️ Identify critical water levels (查詢低水位警戒水庫)

## Setup (安裝設定)

### Prerequisites (前置需求)
1. Python 3.11+
2. Docker (Optional)
3. Google Gemini API Key

### Installation (安裝)
1. Clone the repository.
2. Create `.env` file:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage (使用方法)

### Local Development (本機開發)
Start the ADK Web UI:
```bash
make dev
# or
adk web tw_reservoir
```
Visit `http://localhost:8000` to chat with the agent.

### Docker (Docker 部署)
Build and run the container:
```bash
make build
make run
```

### CLI Mode (命令列模式)
Run the simple CLI interface:
```bash
python tw_reservoir/main.py
```

## Data Source (資料來源)
- [TaiwanStat Water Data](https://www.taiwanstat.com/waters/latest)
- [Water Resources Agency, MOEA](https://data.wra.gov.tw/)

## License
MIT
