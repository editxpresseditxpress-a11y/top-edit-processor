import streamlit as st
import os
import subprocess
from datetime import datetime

# הגדרות דף נקי ומקצועי עם מיתוג של TOP EDIT
st.set_page_config(page_title="TOP EDIT - Secured Processor", page_icon="🎬", layout="centered")

# ==========================================
# מערכת אבטחה: ניהול קודים סודיים
# ==========================================
VALID_CODES = {
    "TOP_PREMIUM_2026": "קוד קבוע עבורך כמנהל",
}

# קוד יומי שמתחלף אוטומטית בכל חצות לפי התאריך (למשל: TOP_1805)
current_date_code = f"TOP_{datetime.now().strftime('%d%m')}" 
VALID_CODES[current_date_code] = "קוד יומי"

if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

# מסך כניסה חסום (יופיע כל עוד המשתמש לא הזין קוד תקין)
if not st.session_state["authenticated"]:
    st.title("🔒 TOP EDIT - Secured Access")
    st.subheader("הגישה לאתר זה מוגבלת למשתמשי פרימיום בלבד.")
    
    user_code = st.text_input("הכנס קוד גישה סודי:", type="password")
    
    if st.button("התחבר למערכת"):
        if user_code in VALID_CODES:
            st.session_state["authenticated"] = True
            st.success("הקוד תקין! המערכת נפתחת...")
            st.rerun()
        else:
            st.error("קוד שגוי או פג תוקף! אנא פנה למנהל האתר לקבלת קוד חדש.")
    st.stop()

# ==========================================
# המשך האתר הראשי (ייחשף רק למי שהזין קוד תקין)
# ==========================================
st.title("🎬 TOP EDIT Custom Processor")
st.caption("Professional 120 FPS & High-Quality Branding | Secured Access Granted")

if st.sidebar.button("יציאה ונעילת אתר 🔒"):
    st.session_state["authenticated"] = False
    st.rerun()

st.write("---")
st.header("1. Video Processing")

use_handbrake = st.checkbox("Use Handbrake Logic (Enable for 2x Balanced Compression)")
uploaded_file = st.file_uploader("Choose a video file", type=["mp4", "mov", "avi"])

if uploaded_file is not None:
    base_name, file_extension = os.path.splitext(uploaded_file.name)
    input_path = f"temp_input_{uploaded_file.name}"
    output_path = f"processed_{uploaded_file.name}.mp4"
    final_download_name = f"{base_name}_TOP_EDIT.mp4"
    
    with open(input_path, "wb") as f:
        f.write(uploaded_file.read())
        
    st.info("הקליפ הועלה בהצלחה. מעבד ומקדד לאיכות מקסימלית עבור טיקטוק...")

    # שומר על האיכות המקורית, ואם הוידאו קטן מ-1080p הוא מקפיץ אותו ל-1080p
    scale_logic = "-vf scale=w='if(gte(iw,ih),if(gt(iw,1920),iw,1920),-2)':h='if(gte(iw,ih),-2,if(gt(ih,1920),ih,1920))'"
    
    if use_handbrake:
        ffmpeg_cmd = f'ffmpeg -i "{input_path}" {scale_logic} -vcodec libx264 -crf 22 -pix_fmt yuv420p -profile:v high -level 4.2 -y "{output_path}"'
    else:
        ffmpeg_cmd = f'ffmpeg -i "{input_path}" {scale_logic} -vcodec libx264 -crf 18 -pix_fmt yuv420p -profile:v high -level 4.2 -y "{output_path}"'

    try:
        subprocess.run(ffmpeg_cmd, shell=True, check=True)
        st.success("העיבוד הסתיים בהצלחה!")
        
        with open(output_path, "rb") as file:
            st.download_button(
                label="📥 הורד סרטון מוכן לטיקטוק",
                data=file,
                file_name=final_download_name,
                mime="video/mp4"
            )
    except Exception as e:
        st.error(f"שגיאה בעיבוד: {e}")
        
    if os.path.exists(input_path): os.remove(input_path)
    if os.path.exists(output_path): os.remove(output_path)

st.write("---")
st.markdown("<p style='text-align: center; color: gray;'>TOP EDIT © 2026 | All Rights Reserved</p>", unsafe_allow_html=True)