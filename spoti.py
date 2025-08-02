import random
import spotipy
import streamlit as st
from spotipy.oauth2 import SpotifyClientCredentials

# ---------- Spotify Setup ----------
SPOTIFY_CLIENT_ID = "6c664ee0246347d4912d169626a05559"
SPOTIFY_CLIENT_SECRET = "5efb23e3c1fa434897a481c73338dda1"
#------------------------------------
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=SPOTIFY_CLIENT_ID,
    client_secret=SPOTIFY_CLIENT_SECRET))

# ---------- Mood to Genre Mapping ----------
mood_to_genre = {
    "happy": "pop",
    "sad": "acoustic",
    "angry": "rock",
    "neutral": "indie",
    "surprise": "electronic",
    "fear": "ambient",
    "disgust": "metal"
}
#-----------supported language--------
supported_language =['Hindi','English','Punjabi','Japanese','Spanish','Korean','Tamil','Telugu']
# ---------- Fetch Songs ----------
def fetch_songs(mood,language,era):
    genre = mood_to_genre.get(mood.lower(), "pop")
    era_to_year = {
        "1960s": "year:1960-1969",
        "1970s": "year:1970-1979",
        "1980s": "year:1980-1989",
        "1990s": "year:1990-1999",
        "2000s": "year:2000-2009",
        "2010s": "year:2010-2019",
        "2020s": "year:2020-2029",
        "All":"year:1960-2029"
    }
    year_filter = era_to_year.get(era,"")
    query = f"{language} {genre} {year_filter}"
    offset = random.randint(0,30)
    results = sp.search(q=query, type='track', limit=10, offset=offset)
    songs = []
    for item in results['tracks']['items']:
        songs.append({
            "name": item['name'],
            "artist": item['artists'][0]['name'],
            "url": item['external_urls']['spotify'],
            "image": item['album']['images'][0]['url']
        })
    return songs

# ---------- Streamlit UI ----------
def main():
    st.title("🎧 MoodMuse - Mood-Based Music Recommender")
    mood = st.selectbox("🧠 Choose your current mood:", list(mood_to_genre.keys()))
    language = st.selectbox("🌍 Choose your preferred language:", supported_language)
    era = "All"#default era
    # Optional override
    with st.expander("🕰️ do you want any specific Era:"):
        user_selected_era = st.selectbox("Select a decade:", [
            "All","2020s", "2010s", "2000s", "1990s", "1980s", "1970s", "1960s"
        ], index=0)

        # Override default if user opens and selects
        era = user_selected_era

    if st.button("🎵 Get Music Recommendations"):
        with st.spinner("🔄 Fetching mood-based songs..."):
            songs = fetch_songs(mood, language,era)
        st.subheader("🎶 Recommended Songs")
        for song in songs:
            st.image(song['image'], width=300)
            st.markdown(f"**{song['name']}** by *{song['artist']}* [▶️ Listen]({song['url']})")
            st.markdown("---")
if __name__ == "__main__":
    main()
