import time
import threading
import keyboard
import pyperclip
import ollama

# Import your clean notification library
import uii

# --- CONFIGURATION ---
MODEL = 'llama3.2:1b'
HOTKEY = 'f9'
# ---------------------

def get_windows_clipboard():
    """Robustly captures clipboard text on Windows."""
    pyperclip.copy("") 
    time.sleep(0.1)
    keyboard.send('ctrl+c') 
    
    for _ in range(20):
        time.sleep(0.05)
        text = pyperclip.paste()
        if text.strip():
            return text
    return None

def clean_ai_output(raw_text):
    """
    Cleans up the messy output from smaller models like 1b.
    Removes 'Here is...' and enforces bullet format.
    """
    lines = raw_text.split('\n')
    cleaned_lines = []
    
    for line in lines:
        line = line.strip()
        # Skip empty lines
        if not line:
            continue
        # Skip "chatty" intro lines
        if line.lower().startswith(("here", "sure", "summary", "in this", "below")):
            continue
            
        # Ensure it looks like a bullet point
        if not line.startswith(("-", "•", "*")):
            line = f"• {line}"
        
        cleaned_lines.append(line)

    # Take only the first 2 points to ensure it fits in notification
    return "\n".join(cleaned_lines)

def run_ai_job(captured_text):
    print("⏳ AI is thinking...")
    try:
        # STRICT Prompt
        prompt = (
            f"SYSTEM: You are a strict summarizer. output ONLY 15 bullet points. not in markdown but plain text "
            f"No intro. No outro. No 'Here are the points'.\n"
            f"USER: Summarize this in 1000 words:\n{captured_text}"
        )
        
        response = ollama.chat(model=MODEL, messages=[
            {'role': 'user', 'content': prompt},
        ])
        
        raw_result = response['message']['content']
        
        # --- FIX: Clean the text before showing it ---
        final_result = clean_ai_output(raw_result)
        
        # Debug print to see what we are sending
        print(f"--- Summary ---\n{final_result}\n---------------")

        notifier = uii.SummaryPopup(title="AI Summary")
        notifier.show(final_result)
        
        print("✅ Notification sent.")
        
    except Exception as e:
        print(f"Error: {e}")

def on_hotkey():
    print("\n[Event] Hotkey detected!")
    text = get_windows_clipboard()
    
    if not text:
        print("❌ No text captured.")
        return
    
    print(f"✅ Text grabbed. Sending to {MODEL}...")
    
    thread = threading.Thread(target=run_ai_job, args=(text,))
    thread.start()

if __name__ == "__main__":
    print(f"🔔 Silent Mode Running ({HOTKEY})...")
    keyboard.add_hotkey(HOTKEY, on_hotkey)
    keyboard.wait()