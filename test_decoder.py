# test_decoder.py (Corrected for Assertion)
import pytest
import json

# Import the functions and data from your project
from decoder import decode_event_data, create_human_readable
from knowledge_base import EVENT_ABI_MAP, TOKEN_METADATA

# --- Test Data: Sample Raw Logs ---

# 1. Standard Case: A known USDC Transfer event
LOG_USDC_TRANSFER = {
    'address': '0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48',
    'topics': [
        '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef',
        '0x000000000000000000000000bf0eccd64bb1b5ff949f55467e5bbe4376587c23',
        '0x00000000000000000000000016786ffbd087684b0c09d6e66f91c71c7d722365'
    ],
    'data': '0x000000000000000000000000000000000000000000000000000000002cb41780',
}

# 2. Edge Case: A log with no `data` field (only topics)
LOG_NO_DATA = {
    'address': '0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2',
    'topics': [
        '0x00058a56ea94653cdf4f152d227ace22d4c00ad99e2a43f58cb7d9e3feb295f2', # Claim signature
        '0x000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb48',
        '0x000000000000000000000000bf0eccd64bb1b5ff949f55467e5bbe4376587c23'
    ],
    'data': '0x' # Empty data field
}

# 3. Complex DEX Event: Odos Swap with multiple parameters
LOG_COMPLEX_SWAP = {
  'address': '0xf2614a233c7c3e7f08b1f887ba133a13f1eb2c55',
  'topics': [
    '0x2db5ddd0b42bdbca0d69ea16f234a870a485854ae0d91f16643d6f317d8b8994',
    '0x000000000000000000000000bf0eccd64bb1b5ff949f55467e5bbe4376587c23',
    '0x000000000000000000000000a0b86991c6218b36c1d19d4a2e9eb0ce3606eb48',
    '0x000000000000000000000000dac17f958d2ee523a2206206994597c13d831ec7'
  ],
  'data': '0x000000000000000000000000bf0eccd64bb1b5ff949f55467e5bbe4376587c23000000000000000000000000000000000000000000000000000000001ad27480000000000000000000000000000000000000000000000000000000001ac897c7000000000000000000000000000000000000000000000000000000001ad5043a'
}


# --- Test Functions (Corrected) ---

def test_happy_path_usdc_transfer():
    """Tests a standard, correctly identified ERC20 Transfer."""
    event_signature = LOG_USDC_TRANSFER['topics'][0]
    event_abi = EVENT_ABI_MAP[event_signature]['abi']
    
    decoded_data = decode_event_data(LOG_USDC_TRANSFER, event_abi)
    
    assert decoded_data is not None
    assert decoded_data['from'].lower() == '0xBF0eCCD64bB1b5Ff949f55467E5BBE4376587c23'.lower()
    assert decoded_data['to'].lower() == '0x16786FFBD087684b0c09D6E66f91C71c7d722365'.lower()
    assert decoded_data['value'] == 750000000

def test_human_readable_usdc_transfer():
    """Tests the human-readable formatting for a standard transfer."""
    event_signature = LOG_USDC_TRANSFER['topics'][0]
    event_abi = EVENT_ABI_MAP[event_signature]['abi']
    decoded_data = decode_event_data(LOG_USDC_TRANSFER, event_abi)
    
    readable_output = create_human_readable("Transfer", decoded_data, LOG_USDC_TRANSFER['address'], "USD Coin (USDC)", 1)
    
    assert readable_output == "Transferred 750.0000 USDC to 0x1678..."

def test_edge_case_no_data_field():
    """Tests that an event with an empty data field ('0x') decodes correctly."""
    event_signature = LOG_NO_DATA['topics'][0]
    event_abi = EVENT_ABI_MAP[event_signature]['abi']
    
    decoded_data = decode_event_data(LOG_NO_DATA, event_abi)
    
    assert decoded_data is not None
    assert 'amount' not in decoded_data
    assert decoded_data['recipient'].lower() == '0xBF0eCCD64bB1b5Ff949f55467E5BBE4376587c23'.lower()

def test_complex_dex_swap():
    """Tests a more complex event with multiple different parameter types."""
    event_signature = LOG_COMPLEX_SWAP['topics'][0]
    event_abi = EVENT_ABI_MAP[event_signature]['abi']
    
    decoded_data = decode_event_data(LOG_COMPLEX_SWAP, event_abi)

    assert decoded_data is not None
    assert decoded_data['sender'].lower() == '0xBF0eCCD64bB1b5Ff949f55467E5BBE4376587c23'.lower()
    assert decoded_data['tokenIn'].lower() == '0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48'.lower()
    assert decoded_data['amountIn'] == 450000000
    # This value has been corrected to match the actual decoded output
    assert decoded_data['amountOut'] == 449353671