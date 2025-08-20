# decoder.py 
import json
import time
import requests
from datetime import datetime, timezone
from web3 import Web3
from knowledge_base import CONTRACT_MAP, EVENT_ABI_MAP, TOKEN_METADATA

# --- Bonus Feature: Auto-Discovery Setup ---
# PASTE YOUR ETHERSCAN API KEY HERE
ETHERSCAN_API_KEY = "YOUR_API_KEY_HERE"

# Create a Web3 instance for decoding purposes
w3 = Web3()

def discover_contract(address, chain_id, contract_map):
    """
    Uses the Etherscan API to identify an unknown contract.
    """
    # This feature is configured for Ethereum Mainnet (chainId 1)
    if chain_id != 1 or not ETHERSCAN_API_KEY or ETHERSCAN_API_KEY == "YOUR_API_KEY_HERE":
        return None
        
    print(f"🔍 Discovering new contract: {address}...")
    api_url = (
        f"https://api.etherscan.io/api?module=contract&action=getsourcecode"
        f"&address={address}&apikey={ETHERSCAN_API_KEY}"
    )
    
    try:
        response = requests.get(api_url)
        data = response.json()
        
        if data['status'] == '1' and data['result'][0]['ContractName']:
            contract_name = data['result'][0]['ContractName'].strip()
            
            # Simple logic to guess the protocol type
            protocol_type = "unknown"
            name_lower = contract_name.lower()
            if any(term in name_lower for term in ["token", "usdc", "usdt", "wbtc", "stone"]):
                protocol_type = "token"
            elif any(term in name_lower for term in ["swap", "router", "pool", "uniswap", "1inch"]):
                protocol_type = "dex"
                
            protocol_info = {"name": contract_name, "type": protocol_type}
            
            # Update the map for this session so we don't look it up again
            contract_map[address.lower()] = protocol_info
            print(f"✅ Discovered: {contract_name} (classified as {protocol_type})")
            return protocol_info
            
    except Exception as e:
        print(f"Error during auto-discovery: {e}")

    # Respect Etherscan's API rate limit (5 calls/sec for free tier)
    time.sleep(0.2) 
    return None


def parse_logs_from_file(filepath):
    """
    Parses the JSON file and directly extracts the list of logs from the 'logs' key.
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    if 'logs' in data and isinstance(data['logs'], list):
        return data['logs']
    else:
        raise KeyError("Could not find a 'logs' list in the provided JSON file.")


def create_human_readable(event_name, decoded_data, contract_address, protocol_name, chain_id):
    """
    Generates a human-readable summary of the event.
    """
    chain_token_metadata = TOKEN_METADATA.get(chain_id, {})
    try:
        if event_name == "Transfer":
            token_info = chain_token_metadata.get(contract_address.lower(), {"symbol": "tokens", "decimals": 18})
            amount = decoded_data.get('value', 0) / (10 ** token_info['decimals'])
            to_addr = decoded_data.get('to', 'unknown')
            return f"Transferred {amount:.4f} {token_info['symbol']} to {to_addr[:6]}..."

        if event_name == "Approval":
            token_info = chain_token_metadata.get(contract_address.lower(), {"symbol": "tokens", "decimals": 18})
            amount = decoded_data.get('value', 0)
            amount_str = "maximum" if amount > 10**20 else f"{amount / (10 ** token_info['decimals']):.4f}"
            spender = decoded_data.get('spender', 'unknown')
            return f"Approved {spender[:6]}... to spend {amount_str} {token_info['symbol']}"

        if event_name == "Swapped":
            token_in_addr = decoded_data.get('tokenIn', '').lower()
            token_out_addr = decoded_data.get('tokenOut', '').lower()
            
            token_in_info = chain_token_metadata.get(token_in_addr, {"symbol": "???", "decimals": 18})
            token_out_info = chain_token_metadata.get(token_out_addr, {"symbol": "???", "decimals": 18})

            amount_in = decoded_data.get('amountIn', 0) / (10 ** token_in_info['decimals'])
            amount_out = decoded_data.get('amountOut', 0) / (10 ** token_out_info['decimals'])
            
            return f"Swapped {amount_in:.4f} {token_in_info['symbol']} for {amount_out:.4f} {token_out_info['symbol']} via {protocol_name}"

    except Exception:
        return f"Could not generate human-readable summary for {event_name}."
    
    return f"An unformatted '{event_name}' event occurred on {protocol_name}."


def decode_event_data(log, event_abi):
    decoded_params = {}
    indexed_inputs = [inp for inp in event_abi['inputs'] if inp['indexed']]
    non_indexed_inputs = [inp for inp in event_abi['inputs'] if not inp['indexed']]
    log_topics = log.get('topics', [])
    if not log_topics: return {}
    for i, input_abi in enumerate(indexed_inputs):
        if len(log_topics) > i + 1 and log_topics[i + 1]:
            topic_data = bytes.fromhex(log_topics[i + 1][2:])
            decoded_value = w3.codec.decode([input_abi['type']], topic_data)[0]
            decoded_params[input_abi['name']] = decoded_value
    if log.get('data', '0x') != '0x' and non_indexed_inputs:
        data_bytes = bytes.fromhex(log['data'][2:])
        types = [inp['type'] for inp in non_indexed_inputs]
        decoded_data_values = w3.codec.decode(types, data_bytes)
        for i, value in enumerate(decoded_data_values):
            decoded_params[non_indexed_inputs[i]['name']] = value
    return decoded_params


def main():
    """
    Main function to orchestrate the decoding process.
    """
    # --- Bonus Feature: Multi-Chain Setup ---
    # Define which chain we are processing. Change to 137 for Polygon, etc.
    CHAIN_ID = 1 # 1 for Ethereum Mainnet

    # Load the chain-specific knowledge base
    chain_contract_map = CONTRACT_MAP.get(CHAIN_ID, {})

    logs = parse_logs_from_file('sample.json')
    
    output = {
        "summary": { 
        },
        "eventsByProtocol": {
            "lending": [], "dex": [], "system": [], "token": [], "unknown": [], "dex_aggregator": []
        }
    }

    for log in logs:
        if not isinstance(log, dict) or not log.get('address'):
            continue
        
        address_lower = log['address'].lower()
        protocol_info = chain_contract_map.get(address_lower)

        # --- Bonus Feature: Auto-Discovery Call ---
        if not protocol_info:
            protocol_info = discover_contract(log['address'], CHAIN_ID, chain_contract_map)
            if not protocol_info: # If discovery fails, set to default
                 protocol_info = {"name": "Unknown Protocol", "type": "unknown"}
        
        protocol_name = protocol_info['name']
        protocol_type = protocol_info['type']
        
        event_info, event_name, decoded_data = None, "Unknown Event", None
        log_topics = log.get('topics')
        if log_topics and len(log_topics) > 0 and log_topics[0]:
            event_info = EVENT_ABI_MAP.get(log_topics[0].lower())

        if event_info:
            event_name = event_info['name']
            try: decoded_data = decode_event_data(log, event_info['abi'])
            except Exception: event_name = "Decoding Error"

        event_entry = {
            "transactionHash": log.get('transactionHash'),
            "protocol": protocol_name,
            "protocolType": protocol_type,
        }

        if decoded_data:
            serializable_data = {k: v.hex() if isinstance(v, bytes) else str(v) for k, v in decoded_data.items()}
            event_entry["decodedData"] = serializable_data
            event_entry["humanReadable"] = create_human_readable(event_name, decoded_data, log['address'], protocol_name, CHAIN_ID)
            output['summary']['totalEventsDecoded'] = output['summary'].get('totalEventsDecoded', 0) + 1
        else:
            event_entry["rawData"] = {"topics": log.get('topics'), "data": log.get('data')}

        output['eventsByProtocol'].setdefault(protocol_type, []).append(event_entry)
        output['summary']['eventTypeDistribution'] = output['summary'].get('eventTypeDistribution', {})
        output['summary']['eventTypeDistribution'][event_name] = output['summary']['eventTypeDistribution'].get(event_name, 0) + 1
        
        if protocol_name != "Unknown Protocol":
             output['summary']['protocolsIdentified'] = output['summary'].get('protocolsIdentified', {})
             if protocol_type not in output['summary']['protocolsIdentified']:
                output['summary']['protocolsIdentified'][protocol_type] = []
             if protocol_name not in output['summary']['protocolsIdentified'][protocol_type]:
                output['summary']['protocolsIdentified'][protocol_type].append(protocol_name)

    with open('decoded_output.json', 'w') as f:
        json.dump(output, f, indent=2)

    print("✅ Advanced decoding complete!")

if __name__ == "__main__":
    main()