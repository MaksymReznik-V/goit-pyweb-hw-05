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
        result = []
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

            for day in all_currency:
                if day is None:
                    continue
                result.append(
                    final_currency.currency_out(day, self.currency_check)
                )
            print(result)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python main.py <days> [currency...]")
        sys.exit()
    try:
        days_quantity = int(sys.argv[1])
    except ValueError:
        print("Days must be integer")
        sys.exit()

    currency_check = list(sys.argv[2:]) or ['USD', 'EUR']

    app = App(days_quantity, currency_check)
    asyncio.run(app.main())

