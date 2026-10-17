import streamlit as st
import preprocesssor
import helper
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
st.sidebar.title("Whatsapp  Chat Analyzer")
uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocesssor.preprocess(data)
    st.dataframe(df)
    user_list= df["user"].unique()
    user_list= user_list.tolist()
    user_list.sort()
    user_list.insert(0,"overall")
    selected_user = st.sidebar.selectbox("Select_user",user_list)
    if st.sidebar.button("show Analysis"):
        num_messages,num_words,num_media,num_links = helper.fetch_stats(selected_user,df)
        col1, col2, col3, col4= st.columns(4)
        with col1:
          st.header("Total_Messages")
          st.title(num_messages)
        with col2:
           st.header("Total words")
           st.title(num_words)
        with col3:
           st.header("total_media")
           st.title(num_media)
        with col4:
            st.header("total_links")
            st.title(num_links)

        if selected_user == "overall":
            st.title("most-busy-users")
            x = helper.fetch_busy_users(df)
            x,new_df= helper.fetch_percentage(df)
            fig, ax = plt.subplots()
            col1, col2 = st.columns(2)
            with col1:
                ax.bar(x.index,x.values,align='center',color='blue')
                plt.xticks(rotation=90)
                st.pyplot(fig)
            with col2:
                st.dataframe(new_df)
                st.header("word cloud")
        wc_df = helper.word_cloud(selected_user,df)
        fig, ax = plt.subplots(figsize=(12,6))
        ax.imshow(wc_df)
        #ax.axis('off')
        st.pyplot(fig)
        common_words=helper.most_common_words(selected_user, df)
        col1, col2 = st.columns(2)
        with col1:
            st.header("most_common_words")
            st.dataframe(common_words)
        with col2:
            st.header("most_popular_words")
            fig, ax = plt.subplots(figsize=(12, 5))
            ax.bar(common_words[0], common_words[1], align='center', color='blue')
            plt.xticks(rotation=90)
            st.pyplot(fig)


