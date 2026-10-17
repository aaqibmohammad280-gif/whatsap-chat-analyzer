from urlextract import URLExtract
import pandas as pd
import wordcloud
from wordcloud import WordCloud
from collections import Counter
extract = URLExtract()
def fetch_stats(selected_user,df):
    if selected_user != "overall":
        df = df[df["user"]==selected_user]
    num_messages = df.shape[0]
    words = []
    for message in df["messages"]:
        words.extend(message.split())
    num_words = len(words)
    num_media= df[df["messages"]=="<Media omitted>"].shape[0]
    links=[]
    for message in df["messages"]:
        links.extend(extract.find_urls(message))
    num_links = len(links)
    return num_messages,num_words,num_media,num_links
def fetch_busy_users(df):
    x=df["user"].value_counts().head()
    return x
def fetch_percentage(df):
    x = df["user"].value_counts().head()
    df=round((df["user"].value_counts() / df.shape[0])*100,2).reset_index().rename(columns={"index":"name","user":"percentage"})
    return x,df
def word_cloud(selected_user,df):
    if selected_user != "overall":
        df = df[df["user"]==selected_user]
    wc=WordCloud(width=500,height=500,max_words=10,background_color="white")
    wc_df= wc.generate(df["messages"].str.cat(sep=" "))
    return wc_df
def most_common_words(selected_user,df):
    if selected_user != "overall":
        df = df[df["user"] == selected_user]
    temp = df[df["messages"] != "<Media omitted>"]
    temp = temp[temp["messages"] != 'This message was deleted']
    f = open("stop_hinglish.txt", "r")
    stopwords = f.read()

    words = []
    for message in temp["messages"]:
        for word in message.lower().split():
            if word not in stopwords:
                words.append(word)
    common_words = pd.DataFrame(Counter(words).most_common(20))
    return common_words