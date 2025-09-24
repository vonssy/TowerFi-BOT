from web3 import Web3
from web3.exceptions import TransactionNotFound
from eth_account import Account
from dotenv import load_dotenv
from aiohttp import ClientResponseError, ClientSession, ClientTimeout, BasicAuth
from aiohttp_socks import ProxyConnector
from fake_useragent import FakeUserAgent
from datetime import datetime
from colorama import *
import asyncio, random, math, time, re, os, pytz

load_dotenv()

wib = pytz.timezone('Asia/Jakarta')

class TowerFi:
    def __init__(self) -> None:
        self.HEADERS = {
            "Accept": "*/*",
            "Accept-Language": "id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7",
            "Origin": "https://devnet.tower.fi",
            "Referer": "https://devnet.tower.fi/",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "cross-site",
            "User-Agent": FakeUserAgent().random
        }
        self.BASE_API = "https://tower-api-production.quasar-labs-main.workers.dev/api/v1"
        self.RPC_URL = "https://eth-sepolia.g.alchemy.com/v2/o8D9JBdvhpw7_3PMPdMrY6gkZikH-yeh"
        self.EXPLORER = "https://sepolia.etherscan.io//tx/"
        self.ETH_CONTRACT_ADDRESS = "0x0000000000000000000000000000000000000000"
        self.WETH_CONTRACT_ADDRESS = "0x7b79995e5f793A07Bc00c21412e50Ecae098E7f9"
        self.USDC_CONTRACT_ADDRESS = "0xF40E9240464482db4B0e95bEAcb14C3dE04C5715"
        self.USDT_CONTRACT_ADDRESS = "0x3fD9A6B3D07c16eA9cD9b8B2Baf62fE2A3fDFabE"
        self.cbBTC_CONTRACT_ADDRESS = "0x0203BA83Ba8a07C82bbd74610c76551b9caBf653"
        self.pumpBTC_CONTRACT_ADDRESS = "0x9713bAC624CEa4E99a01E55d0de7519F4F953420"
        self.SLAY_CONTRACT_ADDRESS = "0xc2c23CFB179ae98C98bF178aE72847DAdAC8880d"
        self.TWR_CONTRACT_ADDRESS = "0x8a2d7B098488cB0fDf68A5Bf796743De6dE5F8c9"
        self.UNION_CONTRACT_ADDRESS = "0xba5eD44733953d79717F6269357C77718C8Ba5ed"
        self.WBABY_CONTRACT_ADDRESS = "0x4E13e8886A29C03b7B8acd77f72f9E96C035268c"
        self.SWAP_ROUTER_ADDRESS = "0x55414C542b7AD44C56741205757Ec0b7007c64C7"
        self.LIQUIDITY_POSITION_ADDRESS = "0xB1F124a9d8c05560EdC077a2E829a3dD432fD83e"
        self.VOTING_ESCROW_ADDRESS = "0x183De4cd07f2cE5b4f08d64f2bCFA533B50D0783"
        self.CONTRACT_ABI = [
            {"type":"function","name":"balanceOf","stateMutability":"view","inputs":[{"name":"address","type":"address"}],"outputs":[{"name":"","type":"uint256"}]},
            {"type":"function","name":"decimals","stateMutability":"view","inputs":[],"outputs":[{"name":"","type":"uint8"}]},
            {"type":"function","name":"allowance","stateMutability":"view","inputs":[{"name":"owner","type":"address"},{"name":"spender","type":"address"}],"outputs":[{"name":"","type":"uint256"}]},
            {"type":"function","name":"approve","stateMutability":"nonpayable","inputs":[{"name":"spender","type":"address"},{"name":"amount","type":"uint256"}],"outputs":[{"name":"","type":"bool"}]},
            {"type":"function","name":"deposit","stateMutability":"payable","inputs":[],"outputs":[]},
            {"type":"function","name":"withdraw","stateMutability":"nonpayable","inputs":[{"name":"wad","type":"uint256"}],"outputs":[]},
            {
                "type":"function",
                "name":"exactInput",
                "stateMutability":"payable",
                "inputs":[
                    {
                        "name":"params",
                        "type":"tuple",
                        "internalType":"struct ISwapRouter.ExactInputParams",
                        "components":[
                            {"name":"path","type":"bytes","internalType":"bytes"},
                            {"name":"recipient","type":"address","internalType":"address"},
                            {"name":"deadline","type":"uint256","internalType":"uint256"},
                            {"name":"amountIn","type":"uint256","internalType":"uint256"},
                            {"name":"amountOutMinimum","type":"uint256","internalType":"uint256"}
                        ]
                    }
                ],
                "outputs":[
                    {"name":"amountOut","type":"uint256","internalType":"uint256"}
                ]
            },
            {
                "type":"function",
                "name":"mint",
                "stateMutability":"payable",
                "inputs":[
                    {
                        "name":"params",
                        "type":"tuple",
                        "internalType":"struct INonfungiblePositionManager.MintParams",
                        "components":[
                            {"name":"token0","type":"address","internalType":"address"},
                            {"name":"token1","type":"address","internalType":"address"},
                            {"name":"tickSpacing","type":"int24","internalType":"int24"},
                            {"name":"tickLower","type":"int24","internalType":"int24"},
                            {"name":"tickUpper","type":"int24","internalType":"int24"},
                            {"name":"amount0Desired","type":"uint256","internalType":"uint256"},
                            {"name":"amount1Desired","type":"uint256","internalType":"uint256"},
                            {"name":"amount0Min","type":"uint256","internalType":"uint256"},
                            {"name":"amount1Min","type":"uint256","internalType":"uint256"},
                            {"name":"recipient","type":"address","internalType":"address"},
                            {"name":"deadline","type":"uint256","internalType":"uint256"},
                            {"name":"sqrtPriceX96","type":"uint160","internalType":"uint160"}
                        ]
                    }
                ],
                "outputs":[
                    {"name":"tokenId","type":"uint256","internalType":"uint256"},
                    {"name":"liquidity","type":"uint128","internalType":"uint128"},
                    {"name":"amount0","type":"uint256","internalType":"uint256"},
                    {"name":"amount1","type":"uint256","internalType":"uint256"}
                ]
            },
            {
                "type":"function",
                "name":"createLock",
                "stateMutability":"nonpayable",
                "inputs":[
                    {"name":"_value","type":"uint256","internalType":"uint256"},
                    {"name":"_lockDuration","type":"uint256","internalType":"uint256"}
                ],
                "outputs":[
                    {"name":"","type":"uint256","internalType":"uint256"}
                ]
            }
        ]
        self.proxies = []
        self.proxy_index = 0
        self.account_proxies = {}
        self.used_nonce = {}
        self.wrap_option = 0
        self.wrap_amount = 0
        self.swap_count = 0
        self.weth_swap_amount = float(os.getenv("WETH_SWAP_AMOUNT"))
        self.usdc_swap_amount = float(os.getenv("USDC_SWAP_AMOUNT"))
        self.usdt_swap_amount = float(os.getenv("USDT_SWAP_AMOUNT"))
        self.cbbtc_swap_amount = float(os.getenv("cbBTC_SWAP_AMOUNT"))
        self.pumpbtc_swap_amount = float(os.getenv("pumpBTC_SWAP_AMOUNT"))
        self.slay_swap_amount = float(os.getenv("SLAY_SWAP_AMOUNT"))
        self.twr_swap_amount = float(os.getenv("TWR_SWAP_AMOUNT"))
        self.union_swap_amount = float(os.getenv("UNION_SWAP_AMOUNT"))
        self.wbaby_swap_amount = float(os.getenv("WBABY_SWAP_AMOUNT"))
        self.liquidity_count = 0
        self.weth_liquidity_amount = float(os.getenv("WETH_LIQUIDITY_AMOUNT"))
        self.usdc_liquidity_amount = float(os.getenv("USDC_LIQUIDITY_AMOUNT"))
        self.usdt_liquidity_amount = float(os.getenv("USDT_LIQUIDITY_AMOUNT"))
        self.cbbtc_liquidity_amount = float(os.getenv("cbBTC_LIQUIDITY_AMOUNT"))
        self.pumpbtc_liquidity_amount = float(os.getenv("pumpBTC_LIQUIDITY_AMOUNT"))
        self.slay_liquidity_amount = float(os.getenv("SLAY_LIQUIDITY_AMOUNT"))
        self.twr_liquidity_amount = float(os.getenv("TWR_LIQUIDITY_AMOUNT"))
        self.union_liquidity_amount = float(os.getenv("UNION_LIQUIDITY_AMOUNT"))
        self.wbaby_liquidity_amount = float(os.getenv("WBABY_LIQUIDITY_AMOUNT"))
        self.lock_count = 0
        self.create_lock_amount = float(os.getenv("CREATE_LOCK_AMOUNT"))
        self.min_delay = 0
        self.max_delay = 0

    def clear_terminal(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def log(self, message):
        print(
            f"{Fore.CYAN + Style.BRIGHT}[ {datetime.now().astimezone(wib).strftime('%x %X %Z')} ]{Style.RESET_ALL}"
            f"{Fore.WHITE + Style.BRIGHT} | {Style.RESET_ALL}{message}",
            flush=True
        )

    def welcome(self):
        print(
            f"""
        {Fore.GREEN + Style.BRIGHT}TowerFi{Fore.BLUE + Style.BRIGHT} Auto BOT
            """
            f"""
        {Fore.GREEN + Style.BRIGHT}Rey? {Fore.YELLOW + Style.BRIGHT}<INI WATERMARK>
            """
        )

    def format_seconds(self, seconds):
        hours, remainder = divmod(seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        return f"{int(hours):02}:{int(minutes):02}:{int(seconds):02}"
    
    async def load_proxies(self):
        filename = "proxy.txt"
        try:
            if not os.path.exists(filename):
                self.log(f"{Fore.RED + Style.BRIGHT}File {filename} Not Found.{Style.RESET_ALL}")
                return
            with open(filename, 'r') as f:
                self.proxies = [line.strip() for line in f.read().splitlines() if line.strip()]
            
            if not self.proxies:
                self.log(f"{Fore.RED + Style.BRIGHT}No Proxies Found.{Style.RESET_ALL}")
                return

            self.log(
                f"{Fore.GREEN + Style.BRIGHT}Proxies Total  : {Style.RESET_ALL}"
                f"{Fore.WHITE + Style.BRIGHT}{len(self.proxies)}{Style.RESET_ALL}"
            )
        
        except Exception as e:
            self.log(f"{Fore.RED + Style.BRIGHT}Failed To Load Proxies: {e}{Style.RESET_ALL}")
            self.proxies = []

    def check_proxy_schemes(self, proxies):
        schemes = ["http://", "https://", "socks4://", "socks5://"]
        if any(proxies.startswith(scheme) for scheme in schemes):
            return proxies
        return f"http://{proxies}"

    def get_next_proxy_for_account(self, token):
        if token not in self.account_proxies:
            if not self.proxies:
                return None
            proxy = self.check_proxy_schemes(self.proxies[self.proxy_index])
            self.account_proxies[token] = proxy
            self.proxy_index = (self.proxy_index + 1) % len(self.proxies)
        return self.account_proxies[token]

    def rotate_proxy_for_account(self, token):
        if not self.proxies:
            return None
        proxy = self.check_proxy_schemes(self.proxies[self.proxy_index])
        self.account_proxies[token] = proxy
        self.proxy_index = (self.proxy_index + 1) % len(self.proxies)
        return proxy
    
    def build_proxy_config(self, proxy=None):
        if not proxy:
            return None, None, None

        if proxy.startswith("socks"):
            connector = ProxyConnector.from_url(proxy)
            return connector, None, None

        elif proxy.startswith("http"):
            match = re.match(r"http://(.*?):(.*?)@(.*)", proxy)
            if match:
                username, password, host_port = match.groups()
                clean_url = f"http://{host_port}"
                auth = BasicAuth(username, password)
                return None, clean_url, auth
            else:
                return None, proxy, None

        raise Exception("Unsupported Proxy Type.")
    
    def generate_address(self, account: str):
        try:
            account = Account.from_key(account)
            address = account.address
            
            return address
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}Status    :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Generate Address Failed {Style.RESET_ALL}"
                f"{Fore.MAGENTA+Style.BRIGHT}-{Style.RESET_ALL}"
                f"{Fore.YELLOW+Style.BRIGHT} {str(e)} {Style.RESET_ALL}                  "
            )
            return None
        
    def mask_account(self, account):
        try:
            mask_account = account[:6] + '*' * 6 + account[-6:]
            return mask_account
        except Exception as e:
            return None
        
    def generate_swap_data(self):
        token_data = {
            "WETH": (self.WETH_CONTRACT_ADDRESS, self.weth_swap_amount),
            "USDC": (self.USDC_CONTRACT_ADDRESS, self.usdc_swap_amount),
            "USDT": (self.USDT_CONTRACT_ADDRESS, self.usdt_swap_amount),
            "cbBTC": (self.cbBTC_CONTRACT_ADDRESS, self.cbbtc_swap_amount),
            "pumpBTC": (self.pumpBTC_CONTRACT_ADDRESS, self.pumpbtc_swap_amount),
            "SLAY": (self.SLAY_CONTRACT_ADDRESS, self.slay_swap_amount),
            "TWR": (self.TWR_CONTRACT_ADDRESS, self.twr_swap_amount),
            "UNION": (self.UNION_CONTRACT_ADDRESS, self.union_swap_amount),
            "WBABY": (self.WBABY_CONTRACT_ADDRESS, self.wbaby_swap_amount)
        }

        tickers = list(token_data.keys())

        while True:
            ticker_in = random.choice(tickers)
            ticker_out = random.choice(tickers)

            if ticker_in == ticker_out:
                continue

            token_in, amount_in = token_data[ticker_in]
            token_out, _ = token_data[ticker_out]

            swap_pair = f"{ticker_in} to {ticker_out}"

            return {
                "pairs": swap_pair, 
                "ticker_in": ticker_in, 
                "ticker_out": ticker_out, 
                "token_in": token_in, 
                "token_out": token_out, 
                "amount_in": amount_in
            }
        
    def generate_liquidity_option(self):
        pools = [
            ("WETH", "USDC", self.WETH_CONTRACT_ADDRESS, self.USDC_CONTRACT_ADDRESS, self.weth_liquidity_amount),
            ("USDT", "USDC", self.USDT_CONTRACT_ADDRESS, self.USDC_CONTRACT_ADDRESS, self.usdt_liquidity_amount),
            # ("cbBTC", "USDC", self.cbBTC_CONTRACT_ADDRESS, self.USDC_CONTRACT_ADDRESS, self.cbbtc_liquidity_amount),
            ("pumpBTC", "USDC", self.pumpBTC_CONTRACT_ADDRESS, self.USDC_CONTRACT_ADDRESS, self.pumpbtc_liquidity_amount),
            ("SLAY", "USDC", self.SLAY_CONTRACT_ADDRESS, self.USDC_CONTRACT_ADDRESS, self.slay_liquidity_amount),
            ("TWR", "USDC", self.TWR_CONTRACT_ADDRESS, self.USDC_CONTRACT_ADDRESS, self.twr_liquidity_amount),
            ("UNION", "USDC", self.UNION_CONTRACT_ADDRESS, self.USDC_CONTRACT_ADDRESS, self.union_liquidity_amount),
            ("WBABY", "USDC", self.WBABY_CONTRACT_ADDRESS, self.USDC_CONTRACT_ADDRESS, self.wbaby_liquidity_amount)
        ]
        
        ticker0, ticker1, token0, token1, amount0 = random.choice(pools)

        liquidity_pools = f"{ticker0}/{ticker1}"

        return {
            "pools": liquidity_pools, 
            "ticker0": ticker0, 
            "ticker1": ticker1, 
            "token0": token0, 
            "token1": token1, 
            "amount0": amount0
        }
        
    def nearest_usable_tick_floor(self, tick: int, tick_spacing: int):
        return math.floor(tick / tick_spacing) * tick_spacing

    def nearest_usable_tick_ceil(self, tick: int, tick_spacing: int):
        return math.ceil(tick / tick_spacing) * tick_spacing
        
    async def extract_swap_quote(self, address: str, token_in: str, token_out: str, amount_in_wei: int, use_proxy: bool):
        try:
            quote = await self.get_quote(address, token_in, token_out, amount_in_wei, use_proxy)
            if not quote: return None, None

            route = quote["route"][0]["route"]
            
            tokens = [t["address"] for t in route["tokenPath"]]
            
            fees = [p["fee"] for p in route["pools"]]
            
            return tokens, fees
        except Exception as e:
            raise Exception(f"Extract Swap Quote Failed: {str(e)}")
        
    async def build_path_data(self, address: str, token_in: str, token_out: str, amount_in_wei: int, use_proxy: bool):
        try:
            tokens, fees = await self.extract_swap_quote(address, token_in, token_out, amount_in_wei, use_proxy)
            if not tokens or not fees: return None

            path = b""
            for i in range(len(fees)):
                path += bytes.fromhex(tokens[i][2:].lower())
                path += fees[i].to_bytes(3, "big")
            path += bytes.fromhex(tokens[-1][2:].lower())

            return path
        except Exception as e:
            raise Exception(f"Build Path Data Failed: {str(e)}")

    async def get_web3_with_check(self, address: str, use_proxy: bool, retries=3, timeout=60):
        request_kwargs = {"timeout": timeout}

        proxy = self.get_next_proxy_for_account(address) if use_proxy else None

        if use_proxy and proxy:
            request_kwargs["proxies"] = {"http": proxy, "https": proxy}

        for attempt in range(retries):
            try:
                web3 = Web3(Web3.HTTPProvider(self.RPC_URL, request_kwargs=request_kwargs))
                web3.eth.get_block_number()
                return web3
            except Exception as e:
                if attempt < retries - 1:
                    await asyncio.sleep(3)
                    continue
                raise Exception(f"Failed to Connect to RPC: {str(e)}")
            
    async def send_raw_transaction_with_retries(self, account, web3, tx, retries=5):
        for attempt in range(retries):
            try:
                signed_tx = web3.eth.account.sign_transaction(tx, account)
                raw_tx = web3.eth.send_raw_transaction(signed_tx.raw_transaction)
                tx_hash = web3.to_hex(raw_tx)
                return tx_hash
            except TransactionNotFound:
                pass
            except Exception as e:
                self.log(
                    f"{Fore.CYAN + Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                    f"{Fore.YELLOW + Style.BRIGHT} [Attempt {attempt + 1}] Send TX Error: {str(e)} {Style.RESET_ALL}"
                )
            await asyncio.sleep(2 ** attempt)
        raise Exception("Transaction Hash Not Found After Maximum Retries")

    async def wait_for_receipt_with_retries(self, web3, tx_hash, retries=5):
        for attempt in range(retries):
            try:
                receipt = await asyncio.to_thread(web3.eth.wait_for_transaction_receipt, tx_hash, timeout=300)
                return receipt
            except TransactionNotFound:
                pass
            except Exception as e:
                self.log(
                    f"{Fore.CYAN + Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                    f"{Fore.YELLOW + Style.BRIGHT} [Attempt {attempt + 1}] Wait for Receipt Error: {str(e)} {Style.RESET_ALL}"
                )
            await asyncio.sleep(2 ** attempt)
        raise Exception("Transaction Receipt Not Found After Maximum Retries")
        
    async def get_token_decimals(self, address: str, asset_address: str, use_proxy: bool, decimals=18, retries=5):
        for attempt in range(retries):
            try:
                web3 = await self.get_web3_with_check(address, use_proxy)

                decimals = 18

                if asset_address != self.ETH_CONTRACT_ADDRESS:
                    contract_address = web3.to_checksum_address(asset_address)
                    token_contract = web3.eth.contract(address=contract_address, abi=self.CONTRACT_ABI)
                    decimals = token_contract.functions.decimals().call()

                return decimals
            except Exception as e:
                if attempt < retries - 1:
                    await asyncio.sleep(3)
                    continue
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                    f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
                )
                return None
        
    async def get_token_balance(self, address: str, asset_address: str, use_proxy: bool, retries=5):
        for attempt in range(retries):
            try:
                web3 = await self.get_web3_with_check(address, use_proxy)

                decimals = await self.get_token_decimals(address, asset_address, use_proxy)

                if asset_address == self.ETH_CONTRACT_ADDRESS:
                    balance = web3.eth.get_balance(address)
                else:
                    contract_address = web3.to_checksum_address(asset_address)
                    token_contract = web3.eth.contract(address=contract_address, abi=self.CONTRACT_ABI)
                    balance = token_contract.functions.balanceOf(address).call()

                token_balance = balance / (10**decimals)

                return token_balance
            except Exception as e:
                if attempt < retries - 1:
                    await asyncio.sleep(3)
                    continue
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                    f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
                )
                return None
            
    async def perform_wrapped(self, account: str, address: str, use_proxy: bool):
        try:
            web3 = await self.get_web3_with_check(address, use_proxy)

            asset_address = web3.to_checksum_address(self.WETH_CONTRACT_ADDRESS)
            amount_to_wei = web3.to_wei(self.wrap_amount, "ether")

            token_contract = web3.eth.contract(address=asset_address, abi=self.CONTRACT_ABI)
            wrap_data = token_contract.functions.deposit()

            estimated_gas = wrap_data.estimate_gas({"from":address, "value":amount_to_wei})
            max_priority_fee = web3.to_wei(1, "gwei")
            max_fee = max_priority_fee

            wrap_tx = wrap_data.build_transaction({
                "from": address,
                "value": amount_to_wei,
                "gas": int(estimated_gas * 1.2),
                "maxFeePerGas": int(max_fee),
                "maxPriorityFeePerGas": int(max_priority_fee),
                "nonce": self.used_nonce[address],
                "chainId": web3.eth.chain_id,
            })

            tx_hash = await self.send_raw_transaction_with_retries(account, web3, wrap_tx)
            receipt = await self.wait_for_receipt_with_retries(web3, tx_hash)
            block_number = receipt.blockNumber
            self.used_nonce[address] += 1

            return tx_hash, block_number
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None, None
        
    async def perform_unwrapped(self, account: str, address: str, use_proxy: bool):
        try:
            web3 = await self.get_web3_with_check(address, use_proxy)

            asset_address = web3.to_checksum_address(self.WETH_CONTRACT_ADDRESS)
            amount_to_wei = web3.to_wei(self.wrap_amount, "ether")

            token_contract = web3.eth.contract(address=asset_address, abi=self.CONTRACT_ABI)
            unwrap_data = token_contract.functions.withdraw(amount_to_wei)

            estimated_gas = unwrap_data.estimate_gas({"from":address})
            max_priority_fee = web3.to_wei(1, "gwei")
            max_fee = max_priority_fee

            unwrap_tx = unwrap_data.build_transaction({
                "from": address,
                "gas": int(estimated_gas * 1.2),
                "maxFeePerGas": int(max_fee),
                "maxPriorityFeePerGas": int(max_priority_fee),
                "nonce": self.used_nonce[address],
                "chainId": web3.eth.chain_id,
            })

            tx_hash = await self.send_raw_transaction_with_retries(account, web3, unwrap_tx)
            receipt = await self.wait_for_receipt_with_retries(web3, tx_hash)
            block_number = receipt.blockNumber
            self.used_nonce[address] += 1

            return tx_hash, block_number
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None, None
        
    async def approving_token(self, account: str, address: str, router_address: str, asset_address: str, amount_in_wei: int, use_proxy: bool):
        try:
            web3 = await self.get_web3_with_check(address, use_proxy)
            
            token_contract = web3.eth.contract(address=asset_address, abi=self.CONTRACT_ABI)
            allowance = token_contract.functions.allowance(address, router_address).call()

            if allowance < amount_in_wei:
                approve_data = token_contract.functions.approve(router_address, amount_in_wei)
                estimated_gas = approve_data.estimate_gas({"from": address})

                max_priority_fee = web3.to_wei(1, "gwei")
                max_fee = max_priority_fee

                approve_tx = approve_data.build_transaction({
                    "from": address,
                    "gas": int(estimated_gas * 1.2),
                    "maxFeePerGas": int(max_fee),
                    "maxPriorityFeePerGas": int(max_priority_fee),
                    "nonce": self.used_nonce[address],
                    "chainId": web3.eth.chain_id,
                })

                tx_hash = await self.send_raw_transaction_with_retries(account, web3, approve_tx)
                receipt = await self.wait_for_receipt_with_retries(web3, tx_hash)
                block_number = receipt.blockNumber
                self.used_nonce[address] += 1

                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Approve  :{Style.RESET_ALL}"
                    f"{Fore.GREEN+Style.BRIGHT} Success {Style.RESET_ALL}                      "
                )
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Block    :{Style.RESET_ALL}"
                    f"{Fore.WHITE+Style.BRIGHT} {block_number} {Style.RESET_ALL}"
                )
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Tx Hash  :{Style.RESET_ALL}"
                    f"{Fore.WHITE+Style.BRIGHT} {tx_hash} {Style.RESET_ALL}"
                )
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Explorer :{Style.RESET_ALL}"
                    f"{Fore.WHITE+Style.BRIGHT} {self.EXPLORER}{tx_hash} {Style.RESET_ALL}"
                )
                await self.print_timer()

            return True
        except Exception as e:
            raise Exception(f"Approving Token Contract Failed: {str(e)}")
        
    async def perform_swap(self, account: str, address: str, swap_data: dict, use_proxy: bool):
        try:
            web3 = await self.get_web3_with_check(address, use_proxy)

            decimals = await self.get_token_decimals(address, swap_data['token_in'], use_proxy)

            amount_in_wei = int(swap_data['amount_in'] * (10**decimals))

            path = await self.build_path_data(address, swap_data['token_in'], swap_data['token_out'], amount_in_wei, use_proxy)
            if not path: return None, None

            router_address = web3.to_checksum_address(self.SWAP_ROUTER_ADDRESS)

            await self.approving_token(account, address, router_address, swap_data['token_in'], amount_in_wei, use_proxy)

            deadline = int(time.time()) + 600

            params = (path, address, deadline, amount_in_wei, 0)

            token_contract = web3.eth.contract(address=router_address, abi=self.CONTRACT_ABI)
            swap_data = token_contract.functions.exactInput(params)

            estimated_gas = swap_data.estimate_gas({"from": address, "value": 0})
            max_priority_fee = web3.to_wei(1, "gwei")
            max_fee = max_priority_fee

            swap_tx = swap_data.build_transaction({
                "from": address,
                "value": 0,
                "gas": int(estimated_gas * 1.2),
                "maxFeePerGas": int(max_fee),
                "maxPriorityFeePerGas": int(max_priority_fee),
                "nonce": self.used_nonce[address],
                "chainId": web3.eth.chain_id,
            })

            tx_hash = await self.send_raw_transaction_with_retries(account, web3, swap_tx)
            receipt = await self.wait_for_receipt_with_retries(web3, tx_hash)
            block_number = receipt.blockNumber
            self.used_nonce[address] += 1

            return tx_hash, block_number
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None, None
        
    async def perform_liquidity(self, account: str, address: str, pools: dict, amount_in_wei0: int, amount_in_wei1: int, tick: int, use_proxy: bool):
        try:
            web3 = await self.get_web3_with_check(address, use_proxy)

            router_address = web3.to_checksum_address(self.LIQUIDITY_POSITION_ADDRESS)

            await self.approving_token(account, address, router_address, pools['token0'], amount_in_wei0, use_proxy)
            await self.approving_token(account, address, router_address, pools['token1'], amount_in_wei1, use_proxy)

            tick_low = self.nearest_usable_tick_floor(tick - 530, 100)
            tick_up = self.nearest_usable_tick_ceil(tick + 470, 100)
            deadline = int(time.time()) + 600

            params = (pools['token0'], pools['token1'], 100, tick_low, tick_up, amount_in_wei0, amount_in_wei1, 0, 0, address, deadline, 0)
            
            token_contract = web3.eth.contract(address=router_address, abi=self.CONTRACT_ABI)
            liquidity_data = token_contract.functions.mint(params)

            estimated_gas = liquidity_data.estimate_gas({"from": address, "value": 0})
            max_priority_fee = web3.to_wei(1, "gwei")
            max_fee = max_priority_fee

            liquidity_tx = liquidity_data.build_transaction({
                "from": address,
                "value": 0,
                "gas": int(estimated_gas * 1.2),
                "maxFeePerGas": int(max_fee),
                "maxPriorityFeePerGas": int(max_priority_fee),
                "nonce": self.used_nonce[address],
                "chainId": web3.eth.chain_id,
            })

            tx_hash = await self.send_raw_transaction_with_retries(account, web3, liquidity_tx)
            receipt = await self.wait_for_receipt_with_retries(web3, tx_hash)
            block_number = receipt.blockNumber
            self.used_nonce[address] += 1

            return tx_hash, block_number
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None, None
        
    async def perform_lock(self, account: str, address: str, asset_address: str, amount: float, use_proxy: bool):
        try:
            web3 = await self.get_web3_with_check(address, use_proxy)

            decimals = await self.get_token_decimals(address, asset_address, use_proxy)

            amount_in_wei = int(amount * (10**decimals))

            router_address = web3.to_checksum_address(self.VOTING_ESCROW_ADDRESS)

            await self.approving_token(account, address, router_address, asset_address, amount_in_wei, use_proxy)

            token_contract = web3.eth.contract(address=router_address, abi=self.CONTRACT_ABI)
            lock_data = token_contract.functions.createLock(amount_in_wei, 31536000)

            estimated_gas = lock_data.estimate_gas({"from": address})
            max_priority_fee = web3.to_wei(1, "gwei")
            max_fee = max_priority_fee

            lock_tx = lock_data.build_transaction({
                "from": address,
                "gas": int(estimated_gas * 1.2),
                "maxFeePerGas": int(max_fee),
                "maxPriorityFeePerGas": int(max_priority_fee),
                "nonce": self.used_nonce[address],
                "chainId": web3.eth.chain_id,
            })

            tx_hash = await self.send_raw_transaction_with_retries(account, web3, lock_tx)
            receipt = await self.wait_for_receipt_with_retries(web3, tx_hash)
            block_number = receipt.blockNumber
            self.used_nonce[address] += 1

            return tx_hash, block_number
        except Exception as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None, None
        
    def print_wrap_question(self):
        while True:
            try:
                wrap_amount = float(input(f"{Fore.YELLOW + Style.BRIGHT}Enter Wrap Amount [ETH] -> {Style.RESET_ALL}").strip())
                if wrap_amount > 0:
                    self.wrap_amount = wrap_amount
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}ETH amount must be > 0.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a float or decimal number.{Style.RESET_ALL}")
    
    def print_unwrap_question(self):
        while True:
            try:
                wrap_amount = float(input(f"{Fore.YELLOW + Style.BRIGHT}Enter Unwrap Amount [WETH] -> {Style.RESET_ALL}").strip())
                if wrap_amount > 0:
                    self.wrap_amount = wrap_amount
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}WETH amount must be > 0.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a float or decimal number.{Style.RESET_ALL}")

    def print_wrap_or_unwarp_option(self):
        while True:
            try:
                print(f"{Fore.GREEN + Style.BRIGHT}Select Option:{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}1. Wrap ETH to WETH{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}2. Unwrap WETH to ETH{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}3. Skipped{Style.RESET_ALL}")
                wrap_option = int(input(f"{Fore.BLUE + Style.BRIGHT}Choose [1/2/3] -> {Style.RESET_ALL}").strip())

                if wrap_option in [1, 2, 3]:
                    wrap_type = (
                        "Wrap ETH to WETH" if wrap_option == 1 else 
                        "Unwrap WETH to ETH" if wrap_option == 2 else 
                        "Skipped"
                    )
                    print(f"{Fore.GREEN + Style.BRIGHT}{wrap_type} Selected.{Style.RESET_ALL}")
                    self.wrap_option = wrap_option

                    if self.wrap_option == 1:
                        self.print_wrap_question()
                    elif self.wrap_option == 2:
                        self.print_unwrap_question()

                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Please enter either 1 or 2.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number (1 or 2).{Style.RESET_ALL}")

    def print_swap_question(self):
        while True:
            try:
                swap_count = int(input(f"{Fore.YELLOW + Style.BRIGHT}Enter Swap Count -> {Style.RESET_ALL}").strip())
                if swap_count > 0:
                    self.swap_count = swap_count
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Swap count must be > 0.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number.{Style.RESET_ALL}")

    def print_liquidity_question(self):
        while True:
            try:
                liquidity_count = int(input(f"{Fore.YELLOW + Style.BRIGHT}Enter Add Liquidity Count -> {Style.RESET_ALL}").strip())
                if liquidity_count > 0:
                    self.liquidity_count = liquidity_count
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Add Liquidity count must be > 0.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number.{Style.RESET_ALL}")

    def print_lock_question(self):
        while True:
            try:
                lock_count = int(input(f"{Fore.YELLOW + Style.BRIGHT}Enter Create Lock Count -> {Style.RESET_ALL}").strip())
                if lock_count > 0:
                    self.lock_count = lock_count
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Create Lock count must be > 0.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number.{Style.RESET_ALL}")

    def print_delay_question(self):
        while True:
            try:
                min_delay = int(input(f"{Fore.YELLOW + Style.BRIGHT}Min Delay For Each Tx -> {Style.RESET_ALL}").strip())
                if min_delay >= 0:
                    self.min_delay = min_delay
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Min Delay must be >= 0.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number.{Style.RESET_ALL}")

        while True:
            try:
                max_delay = int(input(f"{Fore.YELLOW + Style.BRIGHT}Max Delay For Each Tx -> {Style.RESET_ALL}").strip())
                if max_delay >= min_delay:
                    self.max_delay = max_delay
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Max Delay must be >= Min Delay.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number.{Style.RESET_ALL}")
         
    async def print_timer(self):
        for remaining in range(random.randint(self.min_delay, self.max_delay), 0, -1):
            print(
                f"{Fore.CYAN + Style.BRIGHT}[ {datetime.now().astimezone(wib).strftime('%x %X %Z')} ]{Style.RESET_ALL}"
                f"{Fore.WHITE + Style.BRIGHT} | {Style.RESET_ALL}"
                f"{Fore.BLUE + Style.BRIGHT}Wait For{Style.RESET_ALL}"
                f"{Fore.WHITE + Style.BRIGHT} {remaining} {Style.RESET_ALL}"
                f"{Fore.BLUE + Style.BRIGHT}Seconds For Next Tx...{Style.RESET_ALL}",
                end="\r",
                flush=True
            )
            await asyncio.sleep(1)

    def print_question(self):
        while True:
            try:
                print(f"{Fore.GREEN + Style.BRIGHT}Select Option:{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}1. Wrap ETH to WETH{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}2. Unwrap WETH to ETH{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}3. Random Swap{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}4. Add Liquidity{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}5. Create Lock{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}6. Run All Features{Style.RESET_ALL}")
                option = int(input(f"{Fore.BLUE + Style.BRIGHT}Choose [1/2/3/4/5/6] -> {Style.RESET_ALL}").strip())

                if option in [1, 2, 3, 4, 5, 6]:
                    option_type = (
                        "Wrap ETH to WETH" if option == 1 else 
                        "Unwrap WETH to ETH" if option == 2 else 
                        "Random Swap" if option == 3 else
                        "Add Liquidity" if option == 4 else
                        "Create Lock" if option == 5 else
                        "Run All Features"
                    )
                    print(f"{Fore.GREEN + Style.BRIGHT}{option_type} Selected.{Style.RESET_ALL}")
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Please enter either 1, 2, 3, 4, 5, 5, or 6.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number (1, 2, 3, 4, 5, 5, or 6).{Style.RESET_ALL}")

        if option == 1:
            self.print_wrap_question()

        elif option == 2:
            self.print_unwrap_question()

        elif option == 3:
            self.print_swap_question()
            self.print_delay_question()

        elif option == 4:
            self.print_liquidity_question()
            self.print_delay_question()

        elif option == 5:
            self.print_lock_question()
            self.print_delay_question()

        elif option == 6:
            self.print_wrap_or_unwarp_option()
            self.print_swap_question()
            self.print_liquidity_question()
            self.print_lock_question()
            self.print_delay_question()

        while True:
            try:
                print(f"{Fore.WHITE + Style.BRIGHT}1. Run With Proxy{Style.RESET_ALL}")
                print(f"{Fore.WHITE + Style.BRIGHT}2. Run Without Proxy{Style.RESET_ALL}")
                proxy_choice = int(input(f"{Fore.BLUE + Style.BRIGHT}Choose [1/2] -> {Style.RESET_ALL}").strip())

                if proxy_choice in [1, 2]:
                    proxy_type = (
                        "With" if proxy_choice == 2 else 
                        "Without"
                    )
                    print(f"{Fore.GREEN + Style.BRIGHT}Run {proxy_type} Proxy Selected.{Style.RESET_ALL}")
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Please enter either 1 or 2.{Style.RESET_ALL}")
            except ValueError:
                print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter a number (1 or 2).{Style.RESET_ALL}")

        rotate_proxy = False
        if proxy_choice == 1:
            while True:
                rotate_proxy = input(f"{Fore.BLUE + Style.BRIGHT}Rotate Invalid Proxy? [y/n] -> {Style.RESET_ALL}").strip()

                if rotate_proxy in ["y", "n"]:
                    rotate_proxy = rotate_proxy == "y"
                    break
                else:
                    print(f"{Fore.RED + Style.BRIGHT}Invalid input. Enter 'y' or 'n'.{Style.RESET_ALL}")

        return option, proxy_choice, rotate_proxy
    
    async def check_connection(self, proxy_url=None):
        connector, proxy, proxy_auth = self.build_proxy_config(proxy_url)
        try:
            async with ClientSession(connector=connector, timeout=ClientTimeout(total=10)) as session:
                async with session.get(url="https://api.ipify.org?format=json", proxy=proxy, proxy_auth=proxy_auth) as response:
                    response.raise_for_status()
                    return True
        except (Exception, ClientResponseError) as e:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}Status    :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Connection Not 200 OK {Style.RESET_ALL}"
                f"{Fore.MAGENTA+Style.BRIGHT}-{Style.RESET_ALL}"
                f"{Fore.YELLOW+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
            )
            return None
        
    async def get_quote(self, address: str, token_in: str, token_out: str, amount_in_wei: int, use_proxy: bool, retries=5):
        url = (
            f"{self.BASE_API}/swap/quote?tokenIn={token_in}&tokenOut={token_out}&amount={amount_in_wei}"
            "&exactIn=true&exactOut=false&chainId=11155111&slippageTolerance=50&protocols=v3"
        )
        for attempt in range(retries):
            proxy_url = self.get_next_proxy_for_account(address) if use_proxy else None
            connector, proxy, proxy_auth = self.build_proxy_config(proxy_url)
            try:
                async with ClientSession(connector=connector, timeout=ClientTimeout(total=120)) as session:
                    async with session.get(url=url, headers=self.HEADERS, proxy=proxy, proxy_auth=proxy_auth) as response:
                        if response.status == 404:
                            self.log(
                                f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                                f"{Fore.RED+Style.BRIGHT} Fetch Quote Failed {Style.RESET_ALL}"
                                f"{Fore.MAGENTA+Style.BRIGHT}-{Style.RESET_ALL}"
                                f"{Fore.YELLOW+Style.BRIGHT} No Route Found {Style.RESET_ALL}"
                            )
                            return None
                        response.raise_for_status()
                        return await response.json()
            except (Exception, ClientResponseError) as e:
                if attempt < retries - 1:
                    await asyncio.sleep(5)
                    continue
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Message  :{Style.RESET_ALL}"
                    f"{Fore.RED+Style.BRIGHT} Fetch Quote Failed {Style.RESET_ALL}"
                    f"{Fore.MAGENTA+Style.BRIGHT}-{Style.RESET_ALL}"
                    f"{Fore.YELLOW+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
                )
                return None

    async def process_check_connection(self, address: str, use_proxy: bool, rotate_proxy: bool):
        while True:
            proxy = self.get_next_proxy_for_account(address) if use_proxy else None
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}Proxy    :{Style.RESET_ALL}"
                f"{Fore.WHITE + Style.BRIGHT} {proxy} {Style.RESET_ALL}"
            )

            is_valid = await self.check_connection(proxy)
            if not is_valid:
                if rotate_proxy:
                    proxy = self.rotate_proxy_for_account(address)
                    await asyncio.sleep(1)
                    continue

                return False
            
            return True
        
    async def process_perform_wrapped(self, account: str, address: str, use_proxy: bool):
        tx_hash, block_number = await self.perform_wrapped(account, address, use_proxy)
        if tx_hash and block_number:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.GREEN+Style.BRIGHT} Success {Style.RESET_ALL}                      "
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Block    :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {block_number} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Tx Hash  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {tx_hash} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Explorer :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {self.EXPLORER}{tx_hash} {Style.RESET_ALL}"
            )
        else:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Perform On-Chain Failed {Style.RESET_ALL}"
            )

    async def process_perform_unwrapped(self, account: str, address: str, use_proxy: bool):
        tx_hash, block_number = await self.perform_unwrapped(account, address, use_proxy)
        if tx_hash and block_number:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.GREEN+Style.BRIGHT} Success {Style.RESET_ALL}                      "
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Block    :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {block_number} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Tx Hash  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {tx_hash} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Explorer :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {self.EXPLORER}{tx_hash} {Style.RESET_ALL}"
            )
        else:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Perform On-Chain Failed {Style.RESET_ALL}"
            )

    async def process_perform_swap(self, account: str, address: str, swap_data: dict, use_proxy: bool):
        tx_hash, block_number = await self.perform_swap(account, address, swap_data, use_proxy)
        if tx_hash and block_number:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.GREEN+Style.BRIGHT} Success {Style.RESET_ALL}                      "
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Block    :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {block_number} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Tx Hash  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {tx_hash} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Explorer :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {self.EXPLORER}{tx_hash} {Style.RESET_ALL}"
            )
        else:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Perform On-Chain Failed {Style.RESET_ALL}"
            )

    async def process_perform_liquidity(self, account: str, address: str, pools: dict, amount_in_wei0: int, amount_in_wei1: int, tick: int, use_proxy: bool):
        tx_hash, block_number = await self.perform_liquidity(account, address, pools, amount_in_wei0, amount_in_wei1, tick, use_proxy)
        if tx_hash and block_number:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.GREEN+Style.BRIGHT} Success {Style.RESET_ALL}                      "
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Block    :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {block_number} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Tx Hash  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {tx_hash} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Explorer :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {self.EXPLORER}{tx_hash} {Style.RESET_ALL}"
            )
        else:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Perform On-Chain Failed {Style.RESET_ALL}"
            )

    async def process_perform_lock(self, account: str, address: str, asset_address: str, amount: float, use_proxy: bool):
        tx_hash, block_number = await self.perform_lock(account, address, asset_address, amount, use_proxy)
        if tx_hash and block_number:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.GREEN+Style.BRIGHT} Success {Style.RESET_ALL}                      "
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Block    :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {block_number} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Tx Hash  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {tx_hash} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Explorer :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {self.EXPLORER}{tx_hash} {Style.RESET_ALL}"
            )
        else:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Perform On-Chain Failed {Style.RESET_ALL}"
            )

    async def process_option_1(self, account: str, address: str, use_proxy):
        self.log(f"{Fore.CYAN+Style.BRIGHT}Wrap     :{Style.RESET_ALL}                      ")

        self.log(
            f"{Fore.CYAN+Style.BRIGHT}   Amount   :{Style.RESET_ALL}"
            f"{Fore.WHITE+Style.BRIGHT} {self.wrap_amount} ETH {Style.RESET_ALL}"
        )

        balance = await self.get_token_balance(address, self.ETH_CONTRACT_ADDRESS, use_proxy)
        self.log(
            f"{Fore.CYAN+Style.BRIGHT}   Balance  :{Style.RESET_ALL}"
            f"{Fore.WHITE+Style.BRIGHT} {balance} ETH {Style.RESET_ALL}"
        )

        if balance is None:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Fecth ETH Token Balance Failed {Style.RESET_ALL}"
            )
            return

        if balance <= self.wrap_amount:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.YELLOW+Style.BRIGHT} Insufficient ETH Token Balance {Style.RESET_ALL}"
            )
            return
        
        await self.process_perform_wrapped(account, address, use_proxy)

    async def process_option_2(self, account: str, address: str, use_proxy):
        self.log(f"{Fore.CYAN+Style.BRIGHT}Unwrap   :{Style.RESET_ALL}                      ")

        self.log(
            f"{Fore.CYAN+Style.BRIGHT}   Amount   :{Style.RESET_ALL}"
            f"{Fore.WHITE+Style.BRIGHT} {self.wrap_amount} WETH {Style.RESET_ALL}"
        )

        balance = await self.get_token_balance(address, self.WETH_CONTRACT_ADDRESS, use_proxy)
        self.log(
            f"{Fore.CYAN+Style.BRIGHT}   Balance  :{Style.RESET_ALL}"
            f"{Fore.WHITE+Style.BRIGHT} {balance} WETH {Style.RESET_ALL}"
        )

        if balance is None:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.RED+Style.BRIGHT} Fecth WETH Token Balance Failed {Style.RESET_ALL}"
            )
            return

        if balance < self.wrap_amount:
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                f"{Fore.YELLOW+Style.BRIGHT} Insufficient WETH Token Balance {Style.RESET_ALL}"
            )
            return
        
        await self.process_perform_unwrapped(account, address, use_proxy)

    async def process_option_3(self, account: str, address: str, use_proxy):
        self.log(f"{Fore.CYAN+Style.BRIGHT}Swap     :{Style.RESET_ALL}                      ")

        for i in range(self.swap_count):
            self.log(
                f"{Fore.MAGENTA+Style.BRIGHT} ● {Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT}{i+1}{Style.RESET_ALL}"
                f"{Fore.MAGENTA+Style.BRIGHT} Of {Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT}{self.swap_count}{Style.RESET_ALL}                      "
            )

            swap_data = self.generate_swap_data()

            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Pairs    :{Style.RESET_ALL}"
                f"{Fore.BLUE+Style.BRIGHT} {swap_data['pairs']} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Amount   :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {swap_data['amount_in']} {swap_data['ticker_in']} {Style.RESET_ALL}"
            )

            balance = await self.get_token_balance(address, swap_data['token_in'], use_proxy)
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Balance  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {balance} {swap_data['ticker_in']} {Style.RESET_ALL}"
            )

            if balance is None:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.RED+Style.BRIGHT} Fecth {swap_data['ticker_in']} Token Balance Failed {Style.RESET_ALL}"
                )
                continue

            if balance < swap_data['amount_in']:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.YELLOW+Style.BRIGHT} Insufficient {swap_data['ticker_in']} Token Balance {Style.RESET_ALL}"
                )
                continue
            
            await self.process_perform_swap(account, address, swap_data, use_proxy)
            await self.print_timer()

    async def process_option_4(self, account: str, address: str, use_proxy):
        self.log(f"{Fore.CYAN+Style.BRIGHT}Liquidity:{Style.RESET_ALL}                      ")

        for i in range(self.liquidity_count):
            self.log(
                f"{Fore.MAGENTA+Style.BRIGHT} ● {Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT}{i+1}{Style.RESET_ALL}"
                f"{Fore.MAGENTA+Style.BRIGHT} Of {Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT}{self.liquidity_count}{Style.RESET_ALL}                      "
            )

            pools = self.generate_liquidity_option()

            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Pools    :{Style.RESET_ALL}"
                f"{Fore.BLUE+Style.BRIGHT} {pools['pools']} {Style.RESET_ALL}"
            )

            decimals0 = await self.get_token_decimals(address, pools['token0'], use_proxy)
            decimals1 = await self.get_token_decimals(address, pools['token1'], use_proxy)

            amount_in_wei0 = int(pools['amount0'] * (10**decimals0))

            quote = await self.get_quote(address, pools['token0'], pools['token1'], amount_in_wei0, use_proxy)
            if not quote: continue

            tick = quote["route"][0]["route"]["pools"][0]["tickCurrent"]

            amount1 = float(quote["quote"])
            amount_in_wei1 = int(amount1 * (10**decimals1))

            self.log(f"{Fore.CYAN+Style.BRIGHT}   Amount   :{Style.RESET_ALL}")

            self.log(
                f"{Fore.MAGENTA+Style.BRIGHT}      ●{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {pools['amount0']} {pools['ticker0']} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.MAGENTA+Style.BRIGHT}      ●{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {amount1} {pools['ticker1']} {Style.RESET_ALL}"
            )

            self.log(f"{Fore.CYAN+Style.BRIGHT}   Balance  :{Style.RESET_ALL}")

            balance0 = await self.get_token_balance(address, pools['token0'], use_proxy)
            balance1 = await self.get_token_balance(address, pools['token1'], use_proxy)

            self.log(
                f"{Fore.MAGENTA+Style.BRIGHT}      ●{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {balance0} {pools['ticker0']} {Style.RESET_ALL}"
            )
            self.log(
                f"{Fore.MAGENTA+Style.BRIGHT}      ●{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {balance1} {pools['ticker1']} {Style.RESET_ALL}"
            )

            if balance0 is None:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.RED+Style.BRIGHT} Fecth {pools['ticker0']} Token Balance Failed {Style.RESET_ALL}"
                )
                continue

            if balance1 is None:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.RED+Style.BRIGHT} Fecth {pools['ticker1']} Token Balance Failed {Style.RESET_ALL}"
                )
                continue

            if balance0 < pools['amount0']:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.YELLOW+Style.BRIGHT} Insufficient {pools['ticker0']} Token Balance {Style.RESET_ALL}"
                )
                continue

            if balance1 < amount1:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.YELLOW+Style.BRIGHT} Insufficient {pools['ticker1']} Token Balance {Style.RESET_ALL}"
                )
                continue
            
            await self.process_perform_liquidity(account, address, pools, amount_in_wei0, amount_in_wei1, tick, use_proxy)
            await self.print_timer()

    async def process_option_5(self, account: str, address: str, use_proxy):
        self.log(f"{Fore.CYAN+Style.BRIGHT}Lock     :{Style.RESET_ALL}                      ")

        for i in range(self.lock_count):
            self.log(
                f"{Fore.MAGENTA+Style.BRIGHT} ● {Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT}{i+1}{Style.RESET_ALL}"
                f"{Fore.MAGENTA+Style.BRIGHT} Of {Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT}{self.lock_count}{Style.RESET_ALL}                      "
            )

            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Amount   :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {self.create_lock_amount} TWR {Style.RESET_ALL}"
            )

            balance = await self.get_token_balance(address, self.TWR_CONTRACT_ADDRESS, use_proxy)
            self.log(
                f"{Fore.CYAN+Style.BRIGHT}   Balance  :{Style.RESET_ALL}"
                f"{Fore.WHITE+Style.BRIGHT} {balance} TWR {Style.RESET_ALL}"
            )

            if balance is None:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.RED+Style.BRIGHT} Fecth TWR Token Balance Failed {Style.RESET_ALL}"
                )
                continue

            if balance < self.create_lock_amount:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}   Status   :{Style.RESET_ALL}"
                    f"{Fore.YELLOW+Style.BRIGHT} Insufficient TWR Token Balance {Style.RESET_ALL}"
                )
                continue
            
            await self.process_perform_lock(account, address, self.TWR_CONTRACT_ADDRESS, self.create_lock_amount, use_proxy)
            await self.print_timer()

    async def process_accounts(self, account: str, address: str, option: int, use_proxy: bool, rotate_proxy: bool):
        is_valid = await self.process_check_connection(address, use_proxy, rotate_proxy)
        if is_valid:
            try:
                web3 = await self.get_web3_with_check(address, use_proxy)
            except Exception as e:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}Status   :{Style.RESET_ALL}"
                    f"{Fore.RED+Style.BRIGHT} Web3 Not Connected {Style.RESET_ALL}"
                    f"{Fore.MAGENTA+Style.BRIGHT}-{Style.RESET_ALL}"
                    f"{Fore.YELLOW+Style.BRIGHT} {str(e)} {Style.RESET_ALL}"
                )
                return
            
            self.used_nonce[address] = web3.eth.get_transaction_count(address, "pending")
            
            if option == 1:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}Option   :{Style.RESET_ALL}"
                    f"{Fore.BLUE+Style.BRIGHT} Wrap ETH to WETH {Style.RESET_ALL}"
                )
                await self.process_option_1(account, address, use_proxy)

            elif option == 2:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}Option   :{Style.RESET_ALL}"
                    f"{Fore.BLUE+Style.BRIGHT} Unwrap WETH to ETH {Style.RESET_ALL}"
                )
                await self.process_option_2(account, address, use_proxy)

            elif option == 3:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}Option   :{Style.RESET_ALL}"
                    f"{Fore.BLUE+Style.BRIGHT} Random Swap {Style.RESET_ALL}"
                )
                await self.process_option_3(account, address, use_proxy)

            elif option == 4:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}Option   :{Style.RESET_ALL}"
                    f"{Fore.BLUE+Style.BRIGHT} Add Liquidity {Style.RESET_ALL}"
                )
                await self.process_option_4(account, address, use_proxy)

            elif option == 5:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}Option   :{Style.RESET_ALL}"
                    f"{Fore.BLUE+Style.BRIGHT} Create Lock {Style.RESET_ALL}"
                )
                await self.process_option_5(account, address, use_proxy)

            elif option == 6:
                self.log(
                    f"{Fore.CYAN+Style.BRIGHT}Option   :{Style.RESET_ALL}"
                    f"{Fore.BLUE+Style.BRIGHT} Run All Features {Style.RESET_ALL}"
                )

                if self.wrap_option == 1:
                    await self.process_option_1(account, address, use_proxy)
                elif self.wrap_option == 2:
                    await self.process_option_2(account, address, use_proxy)

                await self.process_option_3(account, address, use_proxy) 
                await self.process_option_4(account, address, use_proxy) 
                await self.process_option_5(account, address, use_proxy)

    async def main(self):
        try:
            with open('accounts.txt', 'r') as file:
                accounts = [line.strip() for line in file if line.strip()]

            option, proxy_choice, rotate_proxy = self.print_question()

            use_proxy = True if proxy_choice == 1 else False

            while True:
                self.clear_terminal()
                self.welcome()
                self.log(
                    f"{Fore.GREEN + Style.BRIGHT}Account's Total: {Style.RESET_ALL}"
                    f"{Fore.WHITE + Style.BRIGHT}{len(accounts)}{Style.RESET_ALL}"
                )

                if use_proxy:
                    await self.load_proxies()
                
                separator = "=" * 25
                for account in accounts:
                    if account:
                        address = self.generate_address(account)

                        self.log(
                            f"{Fore.CYAN + Style.BRIGHT}{separator}[{Style.RESET_ALL}"
                            f"{Fore.WHITE + Style.BRIGHT} {self.mask_account(address)} {Style.RESET_ALL}"
                            f"{Fore.CYAN + Style.BRIGHT}]{separator}{Style.RESET_ALL}"
                        )

                        if not address:
                            self.log(
                                f"{Fore.CYAN + Style.BRIGHT}Status    :{Style.RESET_ALL}"
                                f"{Fore.RED + Style.BRIGHT} Invalid Private Key or Library Version Not Supported {Style.RESET_ALL}"
                            )
                            continue

                        await self.process_accounts(account, address, option, use_proxy, rotate_proxy)
                        await asyncio.sleep(3)

                self.log(f"{Fore.CYAN + Style.BRIGHT}={Style.RESET_ALL}"*72)
                seconds = 24 * 60 * 60
                while seconds > 0:
                    formatted_time = self.format_seconds(seconds)
                    print(
                        f"{Fore.CYAN+Style.BRIGHT}[ Wait for{Style.RESET_ALL}"
                        f"{Fore.WHITE+Style.BRIGHT} {formatted_time} {Style.RESET_ALL}"
                        f"{Fore.CYAN+Style.BRIGHT}... ]{Style.RESET_ALL}"
                        f"{Fore.WHITE+Style.BRIGHT} | {Style.RESET_ALL}"
                        f"{Fore.BLUE+Style.BRIGHT}All Accounts Have Been Processed.{Style.RESET_ALL}",
                        end="\r"
                    )
                    await asyncio.sleep(1)
                    seconds -= 1

        except FileNotFoundError:
            self.log(f"{Fore.RED}File 'accounts.txt' Not Found.{Style.RESET_ALL}")
            return
        except Exception as e:
            self.log(f"{Fore.RED+Style.BRIGHT}Error: {e}{Style.RESET_ALL}")
            raise e

if __name__ == "__main__":
    try:
        bot = TowerFi()
        asyncio.run(bot.main())
    except KeyboardInterrupt:
        print(
            f"{Fore.CYAN + Style.BRIGHT}[ {datetime.now().astimezone(wib).strftime('%x %X %Z')} ]{Style.RESET_ALL}"
            f"{Fore.WHITE + Style.BRIGHT} | {Style.RESET_ALL}"
            f"{Fore.RED + Style.BRIGHT}[ EXIT ] TowerFi - BOT{Style.RESET_ALL}                                       "                              
        )