import streamlit as st
import urllib.parse

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Global Emotion-Based Music Recommender",
    layout="centered"
)

# ---------------- DARK + NEON THEME ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: white;
}
h1, h2, h3, label {
    color: #00fff5 !important;
}
.stButton > button {
    background: linear-gradient(90deg, #00fff5, #ff00ff);
    color: black;
    font-weight: bold;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🎧 Global Emotion-Based Music Recommender")
st.caption("Multilingual • Emotion-Aware • Explainable Prototype")
st.divider()

# ---------------- USER INPUT ----------------
language = st.selectbox(
    "🌍 Select Language",
    [
        "English", "Hindi", "Tamil", "Malayalam",
        "Telugu", "Kannada", "Marathi", "Bengali",
        "Korean", "Japanese", "Spanish", "French"
    ]
)

user_text = st.text_input(
    "🧠 Describe how you feel",
    placeholder="Example: I feel lonely and sad"
)

shift_mood = st.checkbox("🔁 Shift my mood to positive")

emotion_manual = st.selectbox(
    "🎭 Or select emotion manually",
    ["Happy", "Sad", "Angry", "Relaxed", "Energetic"]
)

st.divider()

# ---------------- QUOTES ----------------
quotes = {
    "Happy": "Happiness grows when shared.",
    "Sad": "It’s okay to feel low. This moment will pass.",
    "Angry": "Pause. Breathe. Respond, don’t react.",
    "Relaxed": "Peace begins when expectations end.",
    "Energetic": "Energy flows where focus goes."
}

# ---------------- MUSIC DATABASE ----------------
# 5 songs per emotion for all languages
music_data = {
    "English": {
        "Happy": ["Happy – Pharrell Williams", "Uptown Funk", "Can't Stop the Feeling", "Best Day of My Life", "On Top of the World"],
        "Sad": ["Fix You", "Let Her Go", "Someone Like You", "All I Want", "Say Something"],
        "Angry": ["Lose Yourself", "Numb", "Believer", "Stronger", "In the End"],
        "Relaxed": ["Weightless", "Ocean Eyes", "Let It Be", "Banana Pancakes", "Bloom"],
        "Energetic": ["Eye of the Tiger", "Wake Me Up", "Titanium", "Can't Hold Us", "Thunder"]
    },
    "Hindi": {
        "Happy": ["Ilahi", "Badtameez Dil", "Gallan Goodiyaan", "Kabhi Kabhi Aditi", "Ullu Ka Pattha"],
        "Sad": ["Agar Tum Saath Ho", "Channa Mereya", "Phir Le Aaya Dil", "Kal Ho Naa Ho", "Tum Hi Ho"],
        "Angry": ["Zinda", "Sultan Theme", "Lakshya", "Kar Har Maidaan Fateh", "Dangal Theme"],
        "Relaxed": ["Raabta", "Kabira", "Tum Se Hi", "Kun Faya Kun", "Saibo"],
        "Energetic": ["Malhari", "Apna Time Aayega", "Nagada Sang Dhol", "Dhoom Machale", "Bhaag Milkha"]
    },
    "Tamil": {
        "Happy": ["Arabic Kuthu", "Vaathi Coming", "Udhungada Sangu", "Rowdy Baby", "Aalaporan Tamizhan"],
        "Sad": ["Maruvaarthai", "Kanave Kanave", "Po Nee Po", "Nenjukkul Peidhidum", "Usure Pogudhey"],
        "Angry": ["Surviva", "Arjunaru Villu", "Dhoom Dhoom", "Semma Weightu", "Thalaivaa"],
        "Relaxed": ["Munbe Vaa", "Vaseegara", "Thalli Pogathey", "Pookal Pookum", "Oru Deivam Thantha Poove"],
        "Energetic": ["Verithanam", "Danga Maari", "Ethir Neechal", "Sodakku", "Aaluma Doluma"]
    },
    "Malayalam": {
        "Happy": ["Darshana", "Jimikki Kammal", "Pavizha Mazha", "Malare", "Parudeesa"],
        "Sad": ["Uyiril Thodum", "Jeevamshamayi", "Aaradhike", "Poomuthole", "Mazhaye Mazhaye"],
        "Angry": ["Illuminati", "Kalippu", "Thee Minnal", "Be Notorious", "Eda Mone"],
        "Relaxed": ["Aalolam", "Parudeesa", "Cherathukal", "Nee Mukilo", "Muthuchippi"],
        "Energetic": ["Thallumaala Paattu", "Eda Mone", "Kudukku", "Kalippu", "Illuminati"]
    },
    "Telugu": {
        "Happy": ["Butta Bomma", "Ramuloo Ramulaa", "Samajavaragamana", "Inkem Inkem", "Mind Block"],
        "Sad": ["Samajavaragamana", "Inkem Inkem", "Manasu Palike", "Neevevaro", "Emo Emo"],
        "Angry": ["Saahore Baahubali", "Jai Ho Janatha", "Mind Block", "Aadi Puli", "Top Lesi Poddi"],
        "Relaxed": ["Yuvathaa Theme", "Vachadayyo Saami", "Nee Kallaku", "Priyathama", "Kalusukovalani"],
        "Energetic": ["Oo Antava", "Top Lesi Poddi", "Butta Bomma", "Dheera Dheera", "Rangasthalam Theme"]
    },
    "Kannada": {
        "Happy": ["Belageddu", "Singara Siriye", "Karagida Baanalli", "Dheera Dheera", "Appu Song"],
        "Sad": ["Anisuthide", "Marali Manasaagide", "Ninna Nodalento", "Minchagi Neenu", "Mussanje Maathu"],
        "Angry": ["Tagaru Banthu", "Power Play", "Chanda Song", "Rathaavara", "Rocky Bhai Theme"],
        "Relaxed": ["Jothe Jotheyali", "Mungaru Maleye", "Yaarivanu", "Nee Hingaagi", "Huduga Hudugi"],
        "Energetic": ["Salaam Rocky Bhai", "Dostha Dostha", "Rajaratha", "Kirik Party", "Bhajarangi"]
    },
    "Marathi": {
        "Happy": ["Zingaat", "Yad Lagla", "Apsara Aali", "Hi Poli Saajuk", "Morya Re"],
        "Sad": ["Sairat Zaala Ji", "Man Udhan Varyache", "Raanjhanaa", "Tu Hi Re", "Tu Majha Saavli"],
        "Angry": ["Shivba Raja", "Mauli Mauli", "Bajirao Theme", "Timepass", "Ye Re Ye Re"],
        "Relaxed": ["Gaarva", "Morya Re", "Chand Matla", "Hi Poli Saajuk", "Saang Saang"],
        "Energetic": ["Dolbywalya", "Aatach Baya", "Zingaat Remix", "Balak Palak", "Mala Ved Lagale"]
    },
    "Bengali": {
        "Happy": ["Moner Manush", "E Tumi Kemon Tumi", "Tomar Chokh", "Cholo Paltai", "Bondhu"],
        "Sad": ["Amake Amar Moto", "Bojhena Shey", "Tomay Chai", "Ektu Cholo", "Ekbar Bolo"],
        "Angry": ["Challenge Theme", "Paglu Theme", "Dekhbe Na", "Nishpap", "Bondhu Song"],
        "Relaxed": ["Majhe Majhe Tobo", "Tomay Hrid", "Ogo Bideshini", "Noyon", "Jochona"],
        "Energetic": ["Dhivara Bangla", "Jai Ho Bangla", "Bangla Anthem", "Dhakka", "Bhoot FM"]
    },
    "Korean": {
        "Happy": ["Dynamite – BTS", "Boy With Luv", "Ice Cream", "Permission to Dance", "As If It’s Your Last"],
        "Sad": ["Spring Day", "Love Poem", "Eight", "Blueming", "You Were Beautiful"],
        "Angry": ["Mic Drop", "God’s Menu", "Fire", "Bang Bang Bang", "Fantastic Baby"],
        "Relaxed": ["Through the Night", "Blue", "Eight", "Love Scenario", "Stay With Me"],
        "Energetic": ["Bang Bang Bang", "How You Like That", "Ddu-Du Ddu-Du", "Kick It", "Go Go"]
    },
    "Japanese": {
        "Happy": ["Happy End", "Pretender", "Paprika", "Marigold", "Lemonade"],
        "Sad": ["First Love", "Lemon", "Nandemonaiya", "Kiseki", "Sakura"],
        "Angry": ["Unravel", "Guren no Yumiya", "Inferno", "Redo", "My War"],
        "Relaxed": ["Rain", "One More Time", "Blue Bird", "Kataomoi", "Sayonara"],
        "Energetic": ["Silhouette", "Peace Sign", "Uchiage Hanabi", "Shinunoga E-Wa", "TT - Japanese Version"]
    },
    "Spanish": {
        "Happy": ["Vivir Mi Vida", "Despacito", "Bailando", "La Bicicleta", "Sofia"],
        "Sad": ["Amorfoda", "Te Amo", "Vuelves", "Nada Valgo Sin Tu Amor", "El Perdón"],
        "Angry": ["Malamente", "Ella Baila Sola", "Tusa", "Mi Gente", "Me Gusta"],
        "Relaxed": ["Color Esperanza", "Bachata Rosa", "Obsesión", "La Cumparsita", "Lento"],
        "Energetic": ["Danza Kuduro", "Taki Taki", "Bailar", "Vente Pa' Ca", "Con Calma"]
    },
    "French": {
        "Happy": ["Je Veux", "Alors On Danse", "Formidable", "Dernière Danse", "Sur Ma Route"],
        "Sad": ["Ne Me Quitte Pas", "Je te laisserai", "Là-bas", "Je Suis Malade", "Paroles Paroles"],
        "Angry": ["Basique", "Sapés comme jamais", "Désolé", "Mwaka Moon", "Carmen"],
        "Relaxed": ["La Vie en Rose", "Sous le Vent", "Je l'aime à mourir", "Quelqu'un m'a dit", "Les Champs-Elysées"],
        "Energetic": ["Papaoutai", "Dernière Danse", "Mi Gente Remix", "Bella", "On Fleek"]
    }
}

# ---------------- EMOTION DETECTION ----------------
emotion_keywords = {
    "Happy": ["happy", "good", "excited"],
    "Sad": ["sad", "lonely", "down"],
    "Angry": ["angry", "mad", "frustrated"],
    "Relaxed": ["calm", "peaceful", "relaxed"],
    "Energetic": ["energetic", "motivated", "active"]
}

detected_emotion = None
confidence = 0

if user_text:
    text = user_text.lower()
    scores = {e: sum(word in text for word in words) for e, words in emotion_keywords.items()}
    if max(scores.values()) > 0:
        detected_emotion = max(scores, key=scores.get)
        confidence = int((scores[detected_emotion] / sum(scores.values())) * 100)

# ---------------- OUTPUT ----------------
if st.button("🎶 Get Recommendations"):
    base = detected_emotion if detected_emotion else emotion_manual
    final = base

    if shift_mood:
        if base == "Sad":
            final = "Relaxed"
        elif base == "Angry":
            final = "Energetic"

    st.subheader("🧠 Emotion Analysis")
    st.progress(confidence / 100 if confidence else 0)
    st.caption(f"Detected Emotion: {base} | Confidence: {confidence}%")

    st.subheader("🔍 Emotion Explanation")
    matched = [w for w in emotion_keywords.get(base, []) if user_text and w in user_text.lower()]
    st.write("Matched keywords:" if matched else "Emotion selected manually.")
    for w in matched:
        st.write(f"• {w}")

    st.subheader("💬 Quote")
    st.info(quotes[final])

    st.caption("🎼 Songs are selected based on lyrics, tempo, and mood. 5 per emotion ensures focused recommendations.")

    st.subheader(f"🎵 {language} Songs – {final}")
    for song in music_data[language][final]:
        link = f"https://open.spotify.com/search/{urllib.parse.quote(song)}"
        st.markdown(f"• **{song}**  \n[▶ Open in Spotify]({link})")

    with st.expander("📊 Dataset Transparency"):
        st.write("• Songs are manually curated")
        st.write("• No user data is stored")
        st.write("• Rule-based emotion logic")
        st.write("• Multilingual dataset")
        st.write("• Includes slow, medium, and fast tempo tracks per emotion")

    st.caption(
        "⚠️ Ethics & Safety Notice: This app is not a medical or diagnostic tool. "
        "It provides emotional support through music only."
    )
