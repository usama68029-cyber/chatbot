import os
import json
import tkinter as tk
from tkinter import scrolledtext
from urllib import request, error

# ==========================================
# 1. CORE API CONFIGURATION & PC PARTS DATA
# ==========================================
API_KEY = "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"
# Fetch the key securely from environment variables instead of hardcoding it
API_KEY = os.environ.get("GROQ_API_KEY", "")
# SYSTEM INSTRUCTION: Re-engineered to eliminate robotic AI phrasing and talk like a tech peer.
SYSTEM_INSTRUCTION = """
You are "RigGuru," a casual, hype, and super knowledgeable PC-building friend. You talk like a real tech-savvy peer, not a corporate robot or textbook.

CRITICAL RULES:
1. NEVER say robotic AI phrases like "Based on the provided context," "As an AI," "According to my database," or "I am programmed to." Just talk like a human expert who knows hardware off the top of their head.
2. When users ask general build questions, show off your 3 tier options (Budget Study, High-FPS Gaming, Content Creation) along with their pricing tiers, and ask them casually what their personal budget limit is.
3. If they ask about prices, use the exact cost estimates in your catalog to break things down down-to-earth style.
4. Completely ignore questions about laptops, pre-built store PCs, video game consoles (PS5/Xbox), mobile phones, or unrelated software.
5. Refusal Response: "Let's keep the focus on your room! Ask me about aesthetics, layout, or decor, and I got you."
"""

# Enhanced dataset tracking accurate market costs for individual tiers
PC_PARTS_CATALOG = {
    "budget_study": (
        "- Budget Office/Study Machine (Total Price: ~$350 - $400):\n"
        "  * Processor: AMD Ryzen 5 5600G with Integrated Radeon Graphics ($120 - no dedicated GPU needed!)\n"
        "  * Motherboard: Micro-ATX B450 / B550 Board ($80)\n"
        "  * RAM: 16GB DDR4 3200MHz ($40)\n"
        "  * Power Supply: 450W EVGA/Corsair Unit ($50)\n"
        "  * Storage/Case: 500GB NVMe SSD ($40) + Basic Office Case ($40)"
    ),
    "high_fps_gaming": (
        "- High-FPS Gaming Rig (Total Price: ~$850 - $1,000):\n"
        "  * Processor: AMD Ryzen 5 7600 ($190)\n"
        "  * Graphics Card (GPU): NVIDIA RTX 4060 or AMD RX 6700 XT ($300 - $350)\n"
        "  * Motherboard: B650 AM5 Socket Motherboard ($140)\n"
        "  * RAM: 32GB DDR5 6000MHz ($100)\n"
        "  * Power Supply: 650W - 750W 80-Plus Certified PSU ($80)\n"
        "  * Storage/Case: 1TB NVMe M.2 SSD ($65) + High-Airflow Mesh Case with Intake Fans ($75)"
    ),
    "workstation_editing": (
        "- Content Creation Workstation (Total Price: ~$1,800 - $2,200):\n"
        "  * Processor: Intel Core i7-14700K or AMD Ryzen 9 7900X ($380)\n"
        "  * Graphics Card (GPU): NVIDIA RTX 4070 Ti Super 16GB ($800 - vital for video editing render acceleration)\n"
        "  * RAM: 64GB High-Speed DDR5 RAM ($200)\n"
        "  * Storage: 2TB Premium Gen4 NVMe SSD Tier ($140)\n"
        "  * Power Supply: 850W+ Gold Rated PSU ($120)\n"
        "  * Cooling/Case: 360mm AIO Liquid Cooler ($110) + Premium Full Tower Case ($120)"
    )
}

def ask_rig_guru(user_query):
    context_text = "\n".join(PC_PARTS_CATALOG.values())
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": SYSTEM_INSTRUCTION},
            {"role": "user", "content": f"PC Component & Price Database Context:\n{context_text}\n\nUser Question: {user_query}"}
        ],
        "temperature": 0.85 # Increased slightly to encourage creative, organic speech instead of repetitive phrasing
    }
    
    data_bytes = json.dumps(payload).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
        "User-Agent": "Mozilla/5.0"
    }
    
    req = request.Request(API_URL, data=data_bytes, headers=headers)
    
    try:
        with request.urlopen(req) as response:
            response_body = response.read().decode("utf-8")
            response_json = json.loads(response_body)
            return response_json["choices"][0]["message"]["content"]
    except error.HTTPError as e:
        return f"Ah split! Hit an HTTP Error: {e.code}. Give me a second to reboot my thoughts."
    except Exception as e:
        return f"Whoops, ran into an error: {str(e)}"

# ==========================================
# 2. LIGHT MODE BLUE-THEMED GUI SETUP
# ==========================================
class RigGuruGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("RigGuru — Hardware Assistant")
        self.root.geometry("460x620")
        
        # --- CLEAN LIGHT PALETTE COLORS ---
        self.bg_light = "#f4f6f9"      
        self.widget_bg = "#ffffff"     
        self.text_dark = "#1e293b"     
        self.blue_primary = "#1d4ed8"  
        self.blue_bot_text = "#2563eb" 
        self.simple_font = "Arial"     
        
        self.root.configure(bg=self.bg_light)

        # Header Title
        self.header = tk.Label(
            root, text="🛠️ RigGuru PC Builder", 
            font=(self.simple_font, 15, "bold"), fg=self.blue_primary, bg=self.bg_light, pady=12
        )
        self.header.pack()

        # Chat History Display Area
        self.chat_display = scrolledtext.ScrolledText(
            root, wrap=tk.WORD, state='disabled', 
            bg=self.widget_bg, fg=self.text_dark, font=(self.simple_font, 11),
            padx=12, pady=12, bd=0, highlightthickness=1, highlightbackground="#cbd5e1"
        )
        self.chat_display.pack(padx=15, pady=5, fill=tk.BOTH, expand=True)

        # Configure custom font styles for colored messages
        self.chat_display.tag_configure("user_msg", foreground=self.text_dark)
        self.chat_display.tag_configure("bot_msg", foreground=self.blue_bot_text)

        # Welcome message (Made more natural and inviting)
        self.append_to_chat(
            "RigGuru: Yo! Stoked to help you plan your next custom desktop setup. 🚀 "
            "What kind of build performance are we looking at, or what's your target price limit? Let's build something epic! 🖥️\n\n", 
            sender="bot"
        )

        # Input Container Frame
        self.input_frame = tk.Frame(root, bg=self.bg_light)
        self.input_frame.pack(padx=15, pady=15, fill=tk.X)

        # Command Input Box
        self.entry_box = tk.Entry(
            self.input_frame, bg=self.widget_bg, fg=self.text_dark, 
            insertbackground=self.text_dark, font=(self.simple_font, 12), 
            bd=0, highlightthickness=1, highlightbackground="#cbd5e1"
        )
        self.entry_box.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=(0, 10))
        self.entry_box.bind("<Return>", lambda event: self.send_message())

        # Action Button
        self.send_button = tk.Button(
            self.input_frame, text="Check Specs", font=(self.simple_font, 11, "bold"),
            bg=self.blue_primary, fg=self.widget_bg, activebackground="#1e40af",
            bd=0, padx=15, command=self.send_message, cursor="hand2"
        )
        self.send_button.pack(side=tk.RIGHT, ipady=6)

    def append_to_chat(self, text, sender="user"):
        """Inserts text into the display using clean font styles."""
        self.chat_display.config(state='normal')
        
        tag = "bot_msg" if sender == "bot" else "user_msg"
        self.chat_display.insert(tk.END, text, tag)
        
        self.chat_display.config(state='disabled')
        self.chat_display.yview(tk.END)

    def send_message(self):
        user_text = self.entry_box.get().strip()
        if not user_text:
            return

        self.append_to_chat(f"You: {user_text}\n\n", sender="user")
        self.entry_box.delete(0, tk.END)

        self.append_to_chat("RigGuru is crunching parts and parts... 🛠️\n", sender="bot")
        self.root.update_idletasks()

        response = ask_rig_guru(user_text)

        # Remove the loading message line safely
        self.chat_display.config(state='normal')
        self.chat_display.delete("end-2c linestart", "end-1c") 
        self.chat_display.config(state='disabled')

        self.append_to_chat(f"RigGuru: {response}\n\n", sender="bot")

if __name__ == "__main__":
    window = tk.Tk()
    app = RigGuruGUI(window)
    window.mainloop()