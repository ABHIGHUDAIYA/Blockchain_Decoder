# knowledge_base.py 
import json

CONTRACT_MAP = {
    1: { # Ethereum Mainnet
        # Tokens
        "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48": {"name": "USD Coin (USDC)", "type": "token"},
        "0xdac17f958d2ee523a2206206994597c13d831ec7": {"name": "Tether USD (USDT)", "type": "token"},
        "0x2260fac5e5542a773aa44fbcfedf7c193bc2c599": {"name": "Wrapped BTC (WBTC)", "type": "token"},
        "0x98c23e9d8f34fefb1b7bd6a91b7ff122f4e16f5c": {"name": "StakeStone Ether (STONE)", "type": "token"},
        "0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2": {"name": "Aave Interest Bearing USDC (aUSDC)", "type": "token"},
        "0x4e502ab1bb313b3c1311eb0d11b31a6b62988b86": {"name": "MEV Bot Contract", "type": "system"},
        "0xf951e335afb289353dc249e82926178eac7ded78": {"name": "MEV Bot Contract", "type": "system"},

        # DEX & DEX Aggregators
        "0xc36442b4a4522e871399cd717abdd847ab11fe88": {"name": "Uniswap V3: Position Manager", "type": "dex"},
        "0xf2614a233c7c3e7f08b1f887ba133a13f1eb2c55": {"name": "Odos Router", "type": "dex_aggregator"},
        "0xbd3fa81b58ba92a82136038b25adec7066af3155": {"name": "1inch Router", "type": "dex_aggregator"},
        "0x0a992d191deec32afe36203ad87d7d289a738f81": {"name": "ParaSwap Router", "type": "dex_aggregator"},
        "0x39053d51b77dc0d36036fc1fcc8cb819df8ef37a": {"name": "CoW Swap Settlement", "type": "dex"},

        # System/Utility
        "0x000000000022d473030f116ddee9f6b43ac78ba3": {"name": "Permit2", "type": "system"},
    },
    137: { # Polygon
        # You would add Polygon-specific contract addresses here
        # e.g., "0x7ceb23fd6bc0add59e62ac25578270cff1b9f619": {"name": "Wrapped Ether (WETH)", "type": "token"},
    }
}


EVENT_ABI_MAP = {
    "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef": {
        "name": "Transfer", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"from","type":"address"},{"indexed":true,"name":"to","type":"address"},{"indexed":false,"name":"value","type":"uint256"}],"name":"Transfer","type":"event"}]')[0]},
    "0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925": {
        "name": "Approval", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"owner","type":"address"},{"indexed":true,"name":"spender","type":"address"},{"indexed":false,"name":"value","type":"uint256"}],"name":"Approval","type":"event"}]')[0]},
    "0xab8530f87dc9b59234c4623bf917212bb2536d647574c8e7e5da92c2ede0c9f8": {
        "name": "Burn", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"burner","type":"address"},{"indexed":false,"name":"amount","type":"uint256"}],"name":"Burn","type":"event"}]')[0]},
    "0x2db5ddd0b42bdbca0d69ea16f234a870a485854ae0d91f16643d6f317d8b8994": {
        "name": "Swapped", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"sender","type":"address"},{"indexed":true,"name":"tokenIn","type":"address"},{"indexed":true,"name":"tokenOut","type":"address"},{"indexed":false,"name":"recipient","type":"address"},{"indexed":false,"name":"amountIn","type":"uint256"},{"indexed":false,"name":"amountOut","type":"uint256"},{"indexed":false,"name":"exchangeRatio","type":"uint256"}],"name":"Swapped","type":"event"}]')[0]},
    "0x2b627736bca15cd5381dcf80b0bf11fd197d01a037c52b927a881a10fb73ba61": {
        "name": "Mint", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"caller","type":"address"},{"indexed":true,"name":"owner","type":"address"},{"indexed":false,"name":"assets","type":"uint256"},{"indexed":false,"name":"shares","type":"uint256"}],"name":"Mint","type":"event"}]')[0]},
    "0xc6a377bfc4eb120024a8ac08eef205be16b817020812c73223e81d1bdb9708ec": {
        "name": "Approval", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"owner","type":"address"},{"indexed":true,"name":"token","type":"address"},{"indexed":true,"name":"spender","type":"address"},{"indexed":false,"name":"amount","type":"uint160"},{"indexed":false,"name":"expiration","type":"uint48"}],"name":"Approval","type":"event"}]')[0]},
    "0x00058a56ea94653cdf4f152d227ace22d4c00ad99e2a43f58cb7d9e3feb295f2": {
        "name": "Claim", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"token","type":"address"},{"indexed":true,"name":"recipient","type":"address"},{"indexed":false,"name":"amount","type":"uint256"}],"name":"Claim","type":"event"}]')[0]},
    "0x1b2a7ff080b8cb6ff436ce0372e399692bbfb6d4ae5766fd8d58a7b8cc6142e6": {
        "name": "Interacted", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"user","type":"address"},{"indexed":true,"name":"token","type":"address"},{"indexed":false,"name":"amount","type":"uint256"}],"name":"Interacted","type":"event"}]')[0]},
    "0x58200b4c34ae05ee816d710053fff3fb75af4395915d3d2a771b24aa10e3cc5d": {
        "name":"Swapped", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"sender","type":"address"},{"indexed":true,"name":"srcToken","type":"address"},{"indexed":false,"name":"dstToken","type":"address"},{"indexed":false,"name":"dstReceiver","type":"address"},{"indexed":false,"name":"amount","type":"uint256"},{"indexed":false,"name":"spentAmount","type":"uint256"},{"indexed":false,"name":"returnAmount","type":"uint256"}],"name":"Swapped","type":"event"}]')[0]},
    "0x25b428dfde728ccfaddad7e29e4ac23c24ed7fd1a6e3e3f91894a9a073f5dfff": {
        "name":"FeeClaimed", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"recipient","type":"address"},{"indexed":false,"name":"usdcAmount","type":"uint256"},{"indexed":false,"name":"referralAmount","type":"uint256"}],"name":"FeeClaimed","type":"event"}]')[0]},
    "0xe28a9e1df63912c0c77b586c53595df741cbbc554d6831e40f1b5453199a9630": {
        "name":"EthToTokenSwap", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"user","type":"address"},{"indexed":true,"name":"token","type":"address"},{"indexed":false,"name":"ethAmount","type":"uint256"},{"indexed":false,"name":"tokenAmount","type":"uint256"}],"name":"EthToTokenSwap","type":"event"}]')[0]},
    "0xc3ee9f2e5fda98e8066a1f745b2df9285f416fe98cf2559cd21484b3d8743304": {
        "name":"Interaction", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"sender","type":"address"},{"indexed":true,"name":"token","type":"address"},{"indexed":false,"name":"amount","type":"uint256"}],"name":"Interaction","type":"event"}]')[0]},
    "0x458f5fa412d0f69b08dd84872b0215675cc67bc1d5b6fd93300a1c3878b86196": {
        "name":"PointsUpdated", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"user","type":"address"},{"indexed":false,"name":"points","type":"uint256"}],"name":"PointsUpdated","type":"event"}]')[0]},
    "0x4cf25bc1d991c17529c25213d3cc0cda295eeaad5f13f361969b12ea48015f90": {
        "name":"EarlyExit", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"user","type":"address"},{"indexed":false,"name":"asset","type":"address"},{"indexed":false,"name":"amount","type":"uint256"},{"indexed":false,"name":"fee","type":"uint256"}],"name":"EarlyExit","type":"event"}]')[0]},
    "0x44c58d81365b66dd4b1a7f36c25aa97b8c71c361ee4937adc1a00000227db5dd": {
        "name":"BalanceTransfer", "abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"from","type":"address"},{"indexed":true,"name":"to","type":"address"},{"indexed":false,"name":"value","type":"uint256"},{"indexed":false,"name":"index","type":"uint256"}],"name":"BalanceTransfer","type":"event"}]')[0]},
    "0x3115d1449a7b732c986cba18244e897a450f61e1bb8d589cd2e69e6c8924f9f7": {
        "name": "BalanceTransfer","abi": json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"name":"from","type":"address"},{"indexed":true,"name":"to","type":"address"},{"indexed":true,"name":"value","type":"uint256"},{"indexed":false,"name":"index","type":"uint256"}],"name":"BalanceTransfer","type":"event"}]')[0]},
}

TOKEN_METADATA = {
    1: { # Ethereum Mainnet
        "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48": {"symbol": "USDC", "decimals": 6},
        "0xdac17f958d2ee523a2206206994597c13d831ec7": {"symbol": "USDT", "decimals": 6},
        "0x2260fac5e5542a773aa44fbcfedf7c193bc2c599": {"symbol": "WBTC", "decimals": 8},
        "0x98c23e9d8f34fefb1b7bd6a91b7ff122f4e16f5c": {"symbol": "STONE", "decimals": 18},
        "0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2": {"symbol": "aUSDC", "decimals": 6},
    },
    137: { # Polygon
        # You would add Polygon-specific token metadata here
    }
}