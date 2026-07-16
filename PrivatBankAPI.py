import aiohttp, asyncio

class PrivatBankAPI:
    BANK_URL = 'https://api.privatbank.ua/p24api/exchange_rates?json&date='

    def __init__(self, session: aiohttp.ClientSession):
        self.session = session

    async def get_date(self, date_currency):
        url = f'{self.BANK_URL}{date_currency}'

        try:
            async with self.session.get(
                    url,
                    timeout=aiohttp.ClientTimeout(total=10)
            ) as response:

                if response.status != 200:
                    print(
                        f"API error for {date_currency}: "
                        f"HTTP {response.status}"
                    )
                    return None

                data = await response.json()

                if not isinstance(data, dict):
                    print(f"Invalid data for {date_currency}")
                    return None

                if "exchangeRate" not in data:
                    print(f"No exchangeRate for {date_currency}")
                    return None

                return data

        except asyncio.TimeoutError:
            print(f"API timeout for {date_currency}")
            return None

        except aiohttp.ContentTypeError:
            print(f"API returned invalid JSON for {date_currency}")
            return None

        except aiohttp.ClientError as error:
            print(f"Network error for {date_currency}: {error}")
            return None
