import os
from dotenv import load_dotenv

import discord
from discord.ext import commands

load_dotenv()

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

ROLE_NAME = "Student"  # Вкажіть точну назву вашої ролі
WELCOME_CHANNEL_ID = 1538903335954939964  # Вкажіть ID вашого каналу


@bot.event
async def on_ready():
    print(f"Бот {bot.user.name} успішно авторизувався та готовий до роботи!")


@bot.event
async def on_member_update(before, after):
    student_role = discord.utils.get(after.guild.roles, name=ROLE_NAME)

    if not student_role:
        return

    if student_role not in before.roles and student_role in after.roles:
        channel = after.guild.get_channel(WELCOME_CHANNEL_ID)

        if channel:
            student_count = len(student_role.members)

            embed = discord.Embed(
                title="Ласкаво просимо!",
                description=(
                    f"Вітаємо, {after.mention}! \U0001F389\n"
                    f"Ви успішно отримали роль **{student_role.name}**.\n"
                    f"Разом нас уже: {student_count} \U0001F525"
                ),
                color=discord.Color.green(),
            )
            embed.set_thumbnail(url=after.display_avatar.url)
            embed.add_field(
                name="Початок роботи",
                value="Дотримуйтесь правил спільноти та діліться позитивом! \u2728",
                inline=False,
            )

            await channel.send(embed=embed)


if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise RuntimeError(
            "Не знайдено DISCORD_TOKEN. Додайте його у змінні середовища Railway."
        )

    bot.run(token)