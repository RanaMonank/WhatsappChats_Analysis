import streamlit as st
import preprocessor, helper
import matplotlib.pyplot as plt
# from io import StringIO

st.sidebar.title("Whatsapp Chat Analyzer")
# st.sidebar.title("Hi")
uploaded_file = st.sidebar.file_uploader("Choose a file")

# uploaded_file = open("WhatsAppChat.txt",'r', encoding='utf-8')


if uploaded_file is not None:
    
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    # data = uploaded_file.read()
    df = preprocessor.preprocess(data)
    # st.dataframe(df)
    
    user_list = df['user'].unique().tolist()
    user_list.remove('group notification')
    user_list.sort()
    user_list.insert(0, "Overall")
    
    select_user = st.sidebar.selectbox("Show Analysis wrt",user_list)
    
    if st.sidebar.button("Show Analysis"):
        
        # st.dataframe(df)
        
        num_messages, words, num_medie_msg, links = helper.fetch_stats(select_user, df)
        st.title("Top Statistics")
        col1, col2, col3, col4 = st.columns([3,2,2,2])
        with col1:
            st.header("Total Messages")
            st.title(num_messages)
        
        with col2:
            st.header("Total Words")
            st.title(words)
            
        with col3:
            st.header("Total Media")
            st.title(num_medie_msg)
            
        with col4:
            st.header("Total Links")
            st.title(links)
        
        st.header("Most Busy User")
        x, new_df = helper.most_busy_users(df)
        fig, ax = plt.subplots()
        col1, col2 = st.columns([2,1])
        with col1:
            ax.bar(x.index, x.values)
            plt.xticks(rotation='vertical')
            st.pyplot(fig)
        with col2:
            st.dataframe(new_df)
        
        st.header("Word Cloud :")
        df_wc = helper.create_wordcloud(select_user, df)
        fig,ax = plt.subplots()
        plt.imshow(df_wc)
        st.pyplot(fig)
        
        st.title("Most Comment Words :")
        return_df = helper.most_commen_word(select_user, df)
        fig,ax = plt.subplots()
        ax.bar(return_df[0],return_df[1])
        plt.xticks(rotation="vertical")
        col1, col2 = st.columns([1,2])
        with col1:
            st.dataframe(return_df)
        with col2:
            st.pyplot(fig)
            
        timeline = helper.month_timeline(select_user, df)
        fig, ax = plt.subplots()
        ax.plot(timeline['time'].to_numpy(),timeline['msg'].to_numpy(), )
        plt.xticks(rotation='vertical')
        st.pyplot(fig)