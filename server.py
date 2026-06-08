import asyncio
import websockets

clients = set()

async def handle(ws):
    clients.add(ws)
    try:
        async for msg in ws:
            await asyncio.gather(*[
                c.send (msg) for c in clients if c != ws
                ])

    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        clients.remove(ws)

async def main():
    async with websockets.server(handle, "localhost", 6789):

        print("Server running at ws://localhost:6789")

        await asyncio.Future() #Run forever

if __name__ == "__main__":
    asyncio.run(main())


#Explanation:
# clients: a set to store active websocket connections
# handle(ws) registers the client and listens for messages
# asyncio.gaather(..) broadcasts the messaage to all other connected clients
# websockets.serve(...) starts the websocket server on localhost:6789
