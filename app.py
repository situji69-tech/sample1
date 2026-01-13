import streamlit as st
import feedparser
import urllib.parse
from datetime import datetime

# ページ設定
st.set_page_config(
    page_title="AI News Dashboard",
    page_icon="🤖",
    layout="wide"
)

# カスタムCSS
st.markdown("""
<style>
    .news-card {
        background-color: #f9f9f9;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border: 1px solid #e0e0e0;
        transition: transform 0.2s;
    }
    .news-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }
    .news-title {
        font-size: 1.2rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 10px;
    }
    .news-date {
        font-size: 0.8rem;
        color: #666;
        margin-bottom: 10px;
    }
    .news-summary {
        font-size: 1rem;
        color: #333;
        margin-bottom: 15px;
    }
    .news-link a {
        text-decoration: none;
        color: white;
        background-color: #ff4b4b;
        padding: 8px 16px;
        border-radius: 5px;
        font-size: 0.9rem;
    }
    .news-link a:hover {
        background-color: #ff3333;
    }
    /* Dark mode support adjustment */
    @media (prefers-color-scheme: dark) {
        .news-card {
            background-color: #262730;
            border: 1px solid #464b59;
            color: white;
        }
        .news-title {
            color: #64b5f6;
        }
        .news-date {
            color: #aaa;
        }
        .news-summary {
            color: #ddd;
        }
    }
</style>
""", unsafe_allow_html=True)

# サイドバー設定
st.sidebar.title("検索設定")
default_query = "Artificial Intelligence"
search_query = st.sidebar.text_input("検索キーワード", default_query)

# Google News RSS URL生成
encoded_query = urllib.parse.quote(search_query)
rss_url = f"https://news.google.com/rss/search?q={encoded_query}&hl=ja&gl=JP&ceid=JP:ja"

# メインコンテンツ
st.title("🤖 AIニュース収集ダッシュボード")
st.markdown(f"**「{search_query}」** に関連する最新ニュースを表示しています。")

# データ取得と表示
if search_query:
    try:
        feed = feedparser.parse(rss_url)
        
        if not feed.entries:
            st.warning("ニュースが見つかりませんでした。別のキーワードを試してください。")
        else:
            # 3カラムのグリッドレイアウト
            num_cols = 3
            cols = st.columns(num_cols)
            
            for i, entry in enumerate(feed.entries):
                col = cols[i % num_cols]
                
                # 日付のフォーマット処理（可能な場合）
                published = entry.get('published', '日付不明')
                try:
                    # feedparserはstruct_timeを返すことがあるので変換を試みる
                    if hasattr(entry, 'published_parsed') and entry.published_parsed:
                        dt = datetime(*entry.published_parsed[:6])
                        published = dt.strftime('%Y-%m-%d %H:%M')
                except:
                    pass

                # HTMLタグの除去は簡易的に行う（Google Newsの要約にはHTMLが含まれる場合があるため）
                summary = entry.get('summary', '要約なし')
                
                with col:
                    st.markdown(f"""
                    <div class="news-card">
                        <div class="news-title">{entry.title}</div>
                        <div class="news-date">📅 {published}</div>
                        <div class="news-summary">{summary}</div>
                        <div class="news-link">
                            <a href="{entry.link}" target="_blank">記事を読む 🔗</a>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
    except Exception as e:
        st.error(f"エラーが発生しました: {e}")

else:
    st.info("サイドバーで検索キーワードを入力してください。")

