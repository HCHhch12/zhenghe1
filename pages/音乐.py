import streamlit as st

# 定义歌曲数据，包含3首歌的信息：歌名、歌手、专辑图片URL、音频URL
songs = [
    {
        "title": "末世歌者",
        "artist": "封茗囧菌 双笙（陈元汐）",
        "album_cover": "https://p1.music.126.net/iJ-h2ygECtKuzITTh9wqYQ==/17934134160859736.jpg?param=130y130",
        "audio_url": "https://music.163.com/song/media/outer/url?id=429460399.mp3"
    },
    {
        "title": "东京不太热",
        "artist": "封茗囧菌",
        "album_cover": "	https://p2.music.126.net/MLXG0RCDpueah-aFiLUXLg==/109951168634454775.jpg?param=130y130",
        "audio_url": "https://music.163.com/song/media/outer/url?id=34723470.mp3"
    },
    {
        "title": "幹物女(WeiWei)",
        "artist": "封茗囧菌",
        "album_cover": "https://p1.music.126.net/yTWvgmSXFkC0rKJO2nJHhw==/109951168638546975.jpg?param=130y130",
        "audio_url": "https://music.163.com/song/media/outer/url?id=35345243.mp3"
    }
]

# 初始化会话状态，记录当前播放的歌曲索引
if "current_song_idx" not in st.session_state:
    st.session_state.current_song_idx = 0

# 获取当前歌曲信息
current_song = songs[st.session_state.current_song_idx]

# 页面标题
st.title("简易音乐播放器")

# 布局：专辑图片、歌曲信息、切换按钮
col1, col2 = st.columns([1, 3])
with col1:
    st.image(current_song["album_cover"], width=200)
with col2:
    st.header(current_song["title"])
    st.subheader(f"歌手: {current_song['artist']}")
    # 上一首/下一首按钮
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("上一首"):
            if st.session_state.current_song_idx > 0:
                st.session_state.current_song_idx -= 1
            else:
                st.session_state.current_song_idx = len(songs) - 1  # 循环到最后一首
    with col_btn2:
        if st.button("下一首"):
            if st.session_state.current_song_idx < len(songs) - 1:
                st.session_state.current_song_idx += 1
            else:
                st.session_state.current_song_idx = 0  # 循环到第一首

# 播放当前音频
st.audio(current_song["audio_url"])