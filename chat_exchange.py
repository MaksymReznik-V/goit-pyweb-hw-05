import asyncio
import aiohttp
import logging
import websockets
import names

from Currency import Currency
from PrivatBankAPI import PrivatBankAPI

from aiofile import async_open
from datetime import datetime, timedelta
from websockets import WebSocketServerProtocol
from websockets.exceptions import ConnectionClosedOK


logging.basicConfig(level=logging.INFO)

async def write_logs(name_ws, command):

    async with async_open('log.txt', "a") as file:
        return await file.write(f'Date:{datetime.now()} | name_ws:{name_ws} | command:{command}\n')

class Server:
    clients = set()




    async def register(self, ws: WebSocketServerProtocol):
        ws.name = names.get_full_name()
        self.clients.add(ws)
        logging.info(f'{ws.remote_address} connects')

    async def unregister(self, ws: WebSocketServerProtocol):
        self.clients.remove(ws)
        logging.info(f'{ws.remote_address} disconnects')

    async def send_to_clients(self, message: str):
        if self.clients:
            [await client.send(message) for client in self.clients]

    async def ws_handler(self, ws: WebSocketServerProtocol):
        await self.register(ws)
        try:
            await self.distrubute(ws)
        except ConnectionClosedOK:
            pass
        finally:
            await self.unregister(ws)

    async def distrubute(self, ws: WebSocketServerProtocol):


        async for message in ws:
            parts = message.split(' ')

            days = 1
            if len(parts) > 1 and parts[1].isdigit():
                days = int(parts[1])

            if message.startswith('exchange'):
                results = []
                today_date = datetime.now()

                async with aiohttp.ClientSession() as session:
                    api = PrivatBankAPI(session)

                    tasks = [
                        api.get_date(
                            (today_date - timedelta(days=i)).strftime('%d.%m.%Y')
                        )
                        for i in range(days)
                    ]

                    results = await asyncio.gather(*tasks)


                    final = []
                    currency = Currency()

                    for day in results:
                        final.append(currency.currency_out(day, ["USD", "EUR"]))
                    await ws.send("\n".join(str(item) for item in final))
                    await write_logs(ws.name, message)

async def main():
    server = Server()
    async with websockets.serve(server.ws_handler, 'localhost', 8080):
        await asyncio.Future()  # run forever

if __name__ == '__main__':
    asyncio.run(main())
