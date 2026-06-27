import aiohttp

class PrivatBankAPI:
    BANK_URL = 'https://api.privatbank.ua/p24api/exchange_rates?json&date='

    def __init__(self, session: aiohttp.httpClientSession):
        self.session = session

    async def get_date(self, date_currency):
        url = f'{self.BANK_URL}{date_currency}'

        try:
            async with self.session.get(url) as response:
                return await response.json()

        except aiohttp.ClientError as error:
            print(f'Network error: {error}')
            return None