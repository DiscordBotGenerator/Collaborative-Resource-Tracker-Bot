import discord
from discord.ext import commands

class ResourceManager(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.resources = {}

    @commands.command(name='add_resource')
    async def add_resource(self, ctx, resource_name: str, quantity: int):
        """Adds a resource to the tracking system."""
        if resource_name in self.resources:
            await ctx.send(f'Resource {resource_name} already exists.')
            return
        self.resources[resource_name] = {'available': quantity, 'reserved': 0}
        await ctx.send(f'Resource {resource_name} added with {quantity} available.')

    @commands.command(name='request_resource')
    async def request_resource(self, ctx, resource_name: str, quantity: int):
        """Requests a specified quantity of a resource."""
        if resource_name not in self.resources:
            await ctx.send(f'Resource {resource_name} does not exist.')
            return
        if self.resources[resource_name]['available'] < quantity:
            await ctx.send(f'Not enough {resource_name} available. Available: {self.resources[resource_name]['available']}')
            return

        self.resources[resource_name]['available'] -= quantity
        self.resources[resource_name]['reserved'] += quantity
        await ctx.send(f'{quantity} {resource_name} requested. Remaining available: {self.resources[resource_name]['available']}')

async def setup(bot):
    await bot.add_cog(ResourceManager(bot))