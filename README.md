# Huginn - OSINT Data Collection Engine

Automated OSINT collection engine for pr-cybr's rav3n-n3t framework — gathers and structures intelligence feeds for analysis by muninn.

## Overview

Huginn is an OSINT (Open Source Intelligence) data collection tool designed to gather information from various public sources including RSS feeds, APIs, and other structured data sources. The collected data is structured and saved in JSON format for downstream analysis by Muninn.

## Features

- **Multi-Source Collection**: Fetch data from RSS feeds, APIs, and other OSINT sources
- **Structured Output**: Export collected data in JSON format for easy processing
- **Configurable Sources**: Define data sources via YAML configuration
- **Extensible Architecture**: Easy to add new data source types

## Project Structure

```
huginn/
├── src/
│   └── huginn.py          # Main collection script
├── config/
│   ├── sources.yaml       # Data source configuration
│   └── sources.example.yaml  # Example configuration
├── output/                 # Collected data output directory
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/PR-CYBR/huginn.git
cd huginn
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your data sources:
```bash
cp config/sources.example.yaml config/sources.yaml
# Edit config/sources.yaml with your sources
```

## Configuration

Data sources are configured in `config/sources.yaml`. Example configuration:

```yaml
sources:
  - name: "Security News Feed"
    type: "rss"
    url: "https://example.com/security/feed.xml"
    enabled: true
  
  - name: "Threat Intelligence API"
    type: "api"
    url: "https://api.example.com/threats"
    enabled: true
```

## Usage

Run the data collection:

```bash
python src/huginn.py
```

The collected data will be saved to the `output/` directory in JSON format with timestamps.

## Output Format

Collected data is saved as JSON with the following structure:

```json
{
  "timestamp": "2025-10-31T17:19:57Z",
  "source": "Security News Feed",
  "type": "rss",
  "data": [
    {
      "title": "Article Title",
      "link": "https://...",
      "published": "2025-10-31T12:00:00Z",
      "description": "Article description..."
    }
  ]
}
```

## Development Roadmap

- **Phase 1**: Project scaffolding ✓
- **Phase 2**: Implement data collection from sources
- **Phase 3**: Save structured data for Muninn processing

## Integration with Muninn

Huginn outputs structured JSON data that is designed to be consumed by Muninn for further analysis, correlation, and intelligence processing.

## License

Part of the pr-cybr rav3n-n3t framework.

## Contributing

This is part of the PR-CYBR ecosystem. For contributions, please follow the project guidelines.
