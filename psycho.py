import discord
from discord.ext import commands
import asyncio

intents = discord.Intents.default()
intents.members = True  # Needed to access member lists
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.command()
@commands.has_permissions(administrator=True)
async def dm(ctx, role: discord.Role, *, message):
    """DMs all users in a specific role."""
    sent_count = 0
    failed_count = 0

    await ctx.send(f"📨 Starting to DM members with role: {role.name}...")

    for member in role.members:
        if member.bot:
            continue  # Skip bots
        try:
            await member.send(message)
            sent_count += 1
            await asyncio.sleep(2)  # delay to avoid rate limits
        except:
            failed_count += 1

    await ctx.send(f"✅ Done! Sent to {sent_count} members, failed for {failed_count}.")

bot.run("YOUR_BOT_TOKEN")￼Enter
