Of course. Here is the updated `README.md` file with a new section included for running the test cases.

-----

# ⛓️ Universal Blockchain Event Log Decoder

[](https://www.python.org/downloads/)
[](https://opensource.org/licenses/MIT)

A high-performance service designed to identify, classify, and decode raw blockchain event logs from a wide array of DeFi protocols. This tool transforms complex, raw log data into a structured, human-readable JSON format, complete with protocol identification and rich analytics.

## ✨ Features

  - **Multi-Protocol Decoding**: Natively decodes events from various DeFi categories including Tokens (ERC20, ERC721), DEXs (Uniswap), and DEX Aggregators (Odos, 1inch).
  - **Modular & Extensible Architecture**: A clean separation between the decoding engine (`decoder.py`) and the protocol data (`knowledge_base.py`), making it easy to add support for new protocols and events.
  - **Structured JSON Output**: Generates a comprehensive `decoded_output.json` with a summary, analytics, and events organized by protocol type.
  - **Human-Readable Summaries**: Translates complex event data into simple, understandable actions (e.g., "Swapped 450.0000 USDC for 447.9171 USDT via Odos Router").

### 🏆 Bonus Features Implemented

  - **Multi-Chain Support**: The architecture is structured to handle data from multiple EVM chains. The knowledge base is keyed by `chainId`, allowing for easy extension to networks like Polygon, BNB Chain, etc.
  - **Auto-Discovery of Contracts**: The decoder can intelligently query the Etherscan API to identify unknown contracts on the fly, automatically enriching its knowledge base during a session.
  - **DeFi Strategy Detection**: Includes an analytics module (`analytics.py`) that post-processes the decoded output to identify complex patterns, such as a "Collateral Swap" strategy within a single transaction.

## 🚀 Getting Started

Follow these instructions to set up and run the decoder on your local machine.

### Prerequisites

  - Python 3.9 or higher
  - An Etherscan API key (for the optional auto-discovery feature). You can get a free key from [Etherscan.io](https://etherscan.io/apis).

### 1\. Clone the Repository

```bash
git clone https://github.com/ABHIGHUDAIYA/Blockchain_Decoder.git
cd Blockchain_Decoder
```

### 2\. Set Up the Environment

Create and activate a Python virtual environment to manage dependencies.

```bash
# Create the virtual environment
python -m venv venv

# Activate it (Windows)
.\venv\Scripts\Activate.ps1

# Activate it (macOS/Linux)
source venv/bin/activate
```

### 3\. Install Dependencies

Install the required Python libraries using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 4\. Configure the API Key (Optional)

To enable the **Auto-Discovery** bonus feature, open the `decoder.py` file and paste your Etherscan API key into the `ETHERSCAN_API_KEY` variable.

```python
# In decoder.py
ETHERSCAN_API_KEY = "YOUR_API_KEY_HERE"
```

If you leave this blank, the decoder will still work perfectly using only the local `knowledge_base.py`.

## ⚙️ Execution

To run the decoder on the provided `sample.json` file, execute the main script from the root of the project directory.

```bash
python decoder.py
```

The script will process the logs and generate a `decoded_output.json` file containing the results.

To run the DeFi strategy analysis on the output, execute the analytics script:

```bash
python analytics.py
```

## ✅ Running Tests

The project includes a suite of unit tests (`test_decoder.py`) to verify the core decoding logic and ensure resilience against edge cases.

To run the tests, execute the following command from the root directory:

```bash
pytest
```

A successful run will show that all tests have passed:

```text
============================= test session starts ==============================
...
collected 4 items

test_decoder.py ....                                                     [100%]

============================== 4 passed in 0.67s ===============================
```

## 📄 Output File

The `decoded_output.json` file contains two main sections:

1.  **`summary`**: Provides high-level analytics, including the total number of logs processed, events decoded, protocols identified, and the distribution of event types.
2.  **`eventsByProtocol`**: A categorized list of every decoded event, organized by protocol type (e.g., `token`, `dex`, `system`). Each event includes the decoded parameters and a human-readable summary.

-----

## 📌 Notes

  * 🔍 Protocol identification is driven by a curated `knowledge_base.py` containing known contract addresses and event signatures.
  * 🛡️ The decoder is resilient, gracefully handling unknown protocols or events by categorizing them for future analysis without crashing.
  * 💡 The codebase is highly modular. Adding support for a new protocol or event is as simple as updating the `knowledge_base.py` file.
  * 📡 The optional auto-discovery feature uses the Etherscan API to identify new contracts on the fly, making the system extensible.

-----

## 👨‍💻 Author

**Abhi Ghudaiya**

B.Tech CSE (Artificial Intelligence Specialization)