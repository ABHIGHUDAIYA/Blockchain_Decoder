# analytics.py
import json
from collections import defaultdict

def load_and_group_events(filepath):
    """
    Loads the decoded output and groups events by transaction hash.
    """
    with open(filepath, 'r') as f:
        data = json.load(f)

    all_events = []
    for protocol_type, event_list in data['eventsByProtocol'].items():
        all_events.extend(event_list)

    # Group events by transaction hash
    events_by_tx = defaultdict(list)
    for event in all_events:
        if event.get('transactionHash'):
            events_by_tx[event['transactionHash']].append(event)
            
    # Sort events within each transaction by their log index
    for tx_hash in events_by_tx:
        events_by_tx[tx_hash].sort(key=lambda x: x.get('logIndex') or -1)
        
    return events_by_tx

def detect_collateral_swaps(transaction_events):
    """
    Detects a simple Withdraw -> Swap -> Deposit pattern in a transaction.
    """
    event_names = [event.get('eventName') for event in transaction_events]
    
    # Define our pattern (using Aave's event names for this example)
    has_withdraw = "Redeem" in event_names or "Withdraw" in event_names
    has_swap = "Swapped" in event_names
    has_deposit = "Supply" in event_names or "Mint" in event_names
    
    if has_withdraw and has_swap and has_deposit:
        # Check if protocols are of the right type
        protocol_types = {event.get('protocolType') for event in transaction_events}
        if 'lending' in protocol_types and ('dex' in protocol_types or 'dex_aggregator' in protocol_types):
            return True
            
    return False

def main():
    print("Running DeFi Strategy Analysis...")
    events_by_tx = load_and_group_events('decoded_output.json')
    
    strategies_found = 0
    
    for tx_hash, events in events_by_tx.items():
        if detect_collateral_swaps(events):
            print(f"🚀 Collateral Swap strategy detected in transaction: {tx_hash}")
            strategies_found += 1
            
    print(f"\nAnalysis complete. Found {strategies_found} instances of the strategy.")

if __name__ == "__main__":
    main()