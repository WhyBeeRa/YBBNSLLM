import customtkinter as ctk
import requests
import threading

# Define the Ollama API details
OLLAMA_API_URL = "http://localhost:11434/api/chat"
API_KEY = "dummy-api-key-12345"  # As required by the assignment
DEFAULT_MODEL = "qwen:0.5b"

class ChatApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("YBBNSLLM - Local Ollama Chat")
        self.geometry("800x600")
        
        # Configure grid layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Chat display area
        self.chat_display = ctk.CTkTextbox(self, state="disabled", wrap="word", font=("Arial", 14))
        self.chat_display.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="nsew")

        # Input area frame
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)

        # Message entry
        self.msg_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Type your message here...", font=("Arial", 14))
        self.msg_entry.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="ew")
        self.msg_entry.bind("<Return>", self.send_message_event)

        # Send button
        self.send_btn = ctk.CTkButton(self.input_frame, text="Send", command=self.send_message, width=100)
        self.send_btn.grid(row=0, column=1, padx=0, pady=0)
        
        # Initialize conversation history
        self.messages = []
        
        self.append_to_chat("System", f"Welcome to YBBNSLLM! Connected to local Ollama (Model: {DEFAULT_MODEL}).\n")

    def append_to_chat(self, sender, message):
        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", f"{sender}: {message}\n\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.yview("end")

    def send_message_event(self, event):
        self.send_message()

    def send_message(self):
        user_text = self.msg_entry.get().strip()
        if not user_text:
            return
            
        self.append_to_chat("You", user_text)
        self.msg_entry.delete(0, "end")
        
        self.messages.append({"role": "user", "content": user_text})
        
        # Disable input while waiting
        self.msg_entry.configure(state="disabled")
        self.send_btn.configure(state="disabled")
        
        # Run API call in a separate thread so UI doesn't freeze
        threading.Thread(target=self.call_ollama_api, daemon=True).start()

    def call_ollama_api(self):
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": DEFAULT_MODEL,
            "messages": self.messages,
            "stream": False
        }
        
        try:
            response = requests.post(OLLAMA_API_URL, headers=headers, json=payload)
            response.raise_for_status()
            
            data = response.json()
            bot_reply = data.get("message", {}).get("content", "")
            
            self.messages.append({"role": "assistant", "content": bot_reply})
            self.after(0, self.append_to_chat, "Ollama", bot_reply)
            
        except requests.exceptions.RequestException as e:
            error_msg = f"Error communicating with Ollama: {e}"
            self.after(0, self.append_to_chat, "System Error", error_msg)
            
        finally:
            # Re-enable input
            self.after(0, self.enable_input)

    def enable_input(self):
        self.msg_entry.configure(state="normal")
        self.send_btn.configure(state="normal")
        self.msg_entry.focus()

if __name__ == "__main__":
    # Set the theme and color
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")
    
    app = ChatApp()
    app.mainloop()
