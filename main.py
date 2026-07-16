import sys
import aiohttp
import asyncio
from datetime import datetime, timedelta
from PrivatBankAPI import PrivatBankAPI
from Currency import Currency

class App:
    def __init__(self, days_quantity: int, currency_check: list):
        self.days_quantity = days_quantity
        self.currency_check = currency_check

    async def main(self):
        if not (1 <= self.days_quantity <= 10):
            print('Max days 10')
            sys.exit()

        if self.currency_check is None:
            print('Input currency')
            sys.exit()

        async with aiohttp.ClientSession() as session:
            tasks = []
            today_date = datetime.now()

            api = PrivatBankAPI(session)
            final_currency = Currency()

            for day in range(self.days_quantity):
                date_currency = (today_date - timedelta(days=day)).strftime('%d.%m.%Y')
                tasks.append(api.get_date(date_currency))

            all_currency = await asyncio.gather(*tasks)

            result = [
                final_currency.currency_out(day, self.currency_check)
                for day in all_currency
            ]
            print(result)


if __name__ == '__main__':
    days_quantity = int(sys.argv[1])
    currency_check = list(sys.argv[2:]) or ['USD', 'EUR']
    print(currency_check)
    app = App(days_quantity, currency_check)
    asyncio.run(app.main())

