class Currency:

    @staticmethod
    def currency_out(date: dict, currency_check: list):

        date_currency_out = {"date": date['date']}



        for rate in date['exchangeRate']:

            if rate['currency'] in currency_check:
                date_currency_out[rate['currency']] = {
                    "sale": rate['saleRate'],
                    "purchase": rate['purchaseRate']
                }

            """if rate['currency'] == 'USD':
                date_currency_out['USD'] = {
                    "sale": rate['saleRate'],
                    "purchase": rate['purchaseRate']
                }

            if rate['currency'] == 'EUR':
                date_currency_out['EUR'] = {
                    "sale": rate['saleRate'],
                    "purchase": rate['purchaseRate']
                }"""

        return date_currency_out
