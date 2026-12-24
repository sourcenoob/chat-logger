import discord

colors = {
    "reset": "\033[0m",
    "white": "\033[37m",
    "blue": "\033[34m",
    "light_black": "\033[90m",
    "green": "\033[92m",
    "red": "\033[31m"
}

ascii = f'''{colors["blue"]}
            █▀▀ █ █ █▀█ ▀█▀ █   █▀█ █▀▀ █▀▀ █▀▀ █▀█
            ▓░  █▀▓ █▀▓  ▓░ ▓░  █ ▓ ▓░█ ▓░█ ▓▀  ▓▀▄
            ▀▀▀ ▀ ▀ ▀ ▀  ▀  ▀▀▀ ▀▀▀ ▀▀▀ ▀▀▀ ▀▀▀ ▀ ▀'''


def draw():

    print('\n'.center(110).join(s for s in ascii.splitlines()))
    print(
        colors['white'] + '=' * 172,
        colors['light_black'] + 'Version: 1.0'.center(170),
        colors['white'] + '=' * 172,
        end=''
    )

draw()

cli = discord.Client()

chat_id, log_chat_id = input(f'[{colors["green"]}LOG{colors["white"]}] Paste the channel\'s id [chat_id, log_chat_id]:').strip().split(',')



async def web_resend(mes: discord.Message):
    log_chat = cli.get_channel(int(log_chat_id))
    webhooks = await log_chat.webhooks()

    if webhooks:
        for web in webhooks:
            if mes.author.name != web.name:
                await web.edit(name = mes.author.name, avatar = await mes.author.avatar.read())

            if mes.attachments:
                f = [await f.to_file() for f in mes.attachments] #if you dont know how list enhancement works, learn it :3
                await web.send(files = f)

            else: await web.send(mes.content)
    else:
        web = await log_chat.create_webhook(name = mes.author.name, avatar = await mes.author.avatar.read())
        await web.send(mes.content)


@cli.event
async def on_ready(): print(f'[{colors["green"]}LOG{colors["white"]}] Logged on as {cli.user}')

@cli.event
async def on_message(message):
    if message.channel == cli.get_channel(int(chat_id)):
        await web_resend(message)
    else: pass

def main():
    try:
        with open('token.txt', 'r') as f:
            token = f.read()
        cli.run(token, log_handler = None)
    except FileNotFoundError as e:
        token = input(f'[{colors["red"]}{e}{colors["white"]}] You dont have a token.txt file, pls paste your account\'s token so script can create one: ').strip('"')
        with open('token.txt', 'w') as f:
            f.write(token)
        cli.run(token, log_handler = None)

if __name__ == '__main__':
    main()
