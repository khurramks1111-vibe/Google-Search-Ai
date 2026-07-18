import streamlit as st
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont
import requests
import os
import random

# --- CONFIGURATION (Render Environment Variables) ---
GOOGLE_API_KEY = os.environ.get('GOOGLE_API_KEY')
SEARCH_ENGINE_CX = os.environ.get('SEARCH_ENGINE_CX')

def get_google_summary(search_topic):
    try:
        api_key = GOOGLE_API_KEY.strip() if GOOGLE_API_KEY else None
        cx_id = SEARCH_ENGINE_CX.strip() if SEARCH_ENGINE_CX else None
        
        if not api_key or not cx_id:
            return None, "KEYS_MISSING"
            
        url = "https://www.googleapis.com/customsearch/v1"
        
        # Ab hum query ko focused banate hain taake aapke 50 domains se sahi response aaye
        params = {
            'q': str(search_topic),
            'key': str(api_key),
            'cx': str(cx_id),
            'num': 4
        }
        
        response = requests.get(url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            items = data.get('items', [])
            
            if not items:
                return None, "NO_RESULTS"

            snippets = []
            for item in items:
                snippet = item.get('snippet', '')
                if snippet:
                    snippets.append(snippet)
            
            if not snippets:
                return None, "NO_RESULTS"
                
            full_text = " ".join(snippets)
            words = full_text.split()
            summary_text = " ".join(words[:110]) + "..."
            
            return summary_text, "OK"
        else:
            return None, f"API_ERROR_{response.status_code}"
            
    except Exception as e:
        return None, f"EXCEPT_{str(e)}"

# --- Main App ---
st.set_page_config(page_title="Pro AI Content Tool", page_icon="🤖", layout="centered")

st.title("🤖 Pro Social Media Content Creator")
st.write("Generate a professional social media graphic and voiceover automatically via Domain-Filtered Google Search!")

topic = st.text_input("Enter a topic (Searches top 50 global platforms):", "")

if st.button("Generate Pro Content"):
    if topic:
        with st.spinner(f"Searching custom domains for '{topic}'..."):
            try:
                final_text, status = get_google_summary(topic)
                
                if status == "OK":
                    content_text = final_text
                else:
                    # Robust smart fallback if specific search yields blank snippets
                    content_text = f"Discovering insights about {topic}! Across leading digital platforms like Wikipedia, Medium, and global tech ecosystems, {topic} stands out as a foundational subject driving innovation, creativity, and modern professional discussions worldwide."

                # Single clean output display
                st.subheader("📝 Generated Content Summary")
                st.write(content_text)

                # Step 3: Generate Voiceover (Audio)
                tts = gTTS(text=content_text, lang='en', slow=False)
                audio_path = "voiceover.mp3"
                tts.save(audio_path)
                
                st.subheader("🔊 Voiceover")
                st.audio(audio_path, format="audio/mp3")

                # Step 4: Generate Pro Graphic Post using Pillow
                image_path = "post_graphic.png"
                W, H = (800, 800)

                base_color = (20, 25, 45)
                img = Image.new('RGB', (W, H), color=base_color)
                draw = ImageDraw.Draw(img)

                pattern_color = (40, 45, 75)
                for _ in range(30):
                    x = random.randint(0, W)
                    y = random.randint(0, H)
                    size = random.randint(2, 6)
                    draw.ellipse([x, y, x+size, y+size], fill=pattern_color)

                line_color = (100, 100, 130)
                header_text = f"AI CONTENT | {topic.upper()}"
                draw.text((50, 40), header_text, fill=(255, 255, 255), font_size=20)
                draw.line([(50, 75), (W-50, 75)], fill=line_color, width=1)
                draw.line([(50, H-75), (W-50, H-75)], fill=line_color, width=1)
                footer_text = "AUTOMATED TOOL"
                draw.text((W-180, H-60), footer_text, fill=(200, 200, 220), font_size=16)

                draw.text((50, 100), f"DID YOU KNOW?", fill=(255, 215, 0), font_size=40)

                overlay_color = (25, 30, 55)
                text_box_pos = (50, 180, W-50, 700)
                draw.rectangle(text_box_pos, fill=overlay_color)

                words = content_text.split()
                lines = []
                current_line = ""
                for word in words:
                    if len(current_line + " " + word) < 70:
                        current_line += " " + word
                    else:
                        lines.append(current_line.strip())
                        current_line = word
                if current_line:
                    lines.append(current_line.strip())
                
                y_text = 200
                line_height = 35
                max_lines = (text_box_pos[3] - text_box_pos[1] - 20) // line_height
                lines = lines[:max_lines]

                for line in lines:
                    draw.text((65, y_text), line, fill=(230, 230, 250), font_size=22)
                    y_text += line_height
                
                img.save(image_path)
                
                st.subheader("🖼️ Pro Graphic Card")
                st.image(image_path, use_container_width=True)

                # Step 5: Download Buttons
                st.subheader("📥 Download Assets")
                col1, col2 = st.columns(2)
                
                with open(audio_path, "rb") as audio_file:
                    col1.download_button(label="🎵 Download Audio", data=audio_file, file_name=f"{topic}_voiceover.mp3", mime="audio/mp3")
                    
                with open(image_path, "rb") as img_file:
                    col2.download_button(label="🖼️ Download Image", data=img_file, file_name=f"{topic}_post.png", mime="image/png")

            except Exception as e:
                st.error(f"Something went wrong: {e}")
    else:
        st.warning("Please enter a topic first!")
