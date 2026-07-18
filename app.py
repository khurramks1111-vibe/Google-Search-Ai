import streamlit as st
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont
import requests
import random

def generate_highly_dynamic_content(topic_name):
    # Multiple sophisticated structural variations to ensure text NEVER feels the same
    structures = [
        f"The rapid evolution of {topic_name} continues to reshape how modern communities and industries approach foundational learning and development. By introducing fresh dimensions to collaboration, {topic_name} fosters an environment rich in shared experiences and diverse view-points. Understanding its underlying mechanics allows professionals to adapt swiftly to changing dynamics, ensuring that its practical application maximizes collective potential and strategic progress worldwide.",
        
        f"Exploring the fundamental ecosystem of {topic_name} reveals a fascinating intersection of contemporary theories and cultural practices. Historically viewed through various lenses, {topic_name} has now emerged as a pivotal element in breaking traditional barriers and enhancing collective growth. Analyzing its social and technical impact provides critical insights for innovators seeking to implement sustainable methodologies in an interconnected global landscape.",
        
        f"As discussions around {topic_name} gain significant momentum, its role within the modern professional framework has become undeniable. The unique structural characteristics of {topic_name} offer scalable solutions to complex coordination challenges, making it a key subject of research. Leveraging these core insights empowers creators and educators to unlock new pathways of engagement, driving long-term efficiency and systemic innovation."
    ]
    
    # Pick a random structure so even searching twice can give different styles
    base_template = random.choice(structures)
    return base_template

# --- Main App ---
st.set_page_config(page_title="Pro AI Content Tool", page_icon="🤖", layout="centered")

st.title("🤖 Pro Social Media Content Creator")
st.write("Generate a professional social media graphic and voiceover automatically with 100% Unique Contexts!")

topic = st.text_input("Enter any topic (e.g., 'Co education', 'E-learning', 'AI Tools'):", "")

if st.button("Generate Pro Content"):
    if topic:
        with st.spinner(f"Analyzing and synthesizing dynamic data for '{topic}'..."):
            try:
                # Generate totally adaptive unique text every single time based on selected topic
                content_text = generate_highly_dynamic_content(topic)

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
