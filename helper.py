from urlextract import URLExtract
from wordcloud import WordCloud
from collections import Counter
import pandas as pd

extract = URLExtract()
f = open("stop_hinglish.txt", 'r')
stop_word = f.read()
def fetch_stats(selected_user, df):
    
    if selected_user != "Overall":
        df = df[df['user'] == selected_user]
    
    num_messages = df.shape[0]
    words = []
    for message in df['msg']:
        words.extend(message.split())
        
    num_medie_msg = df[df['msg'] == "<Media omitted>\n"].shape[0]
    
    links = []
    for message in df['msg']:
        links.append(extract.find_urls(message))
    return num_messages, len(words), num_medie_msg, len(links)
            
    
    # if selected_user == "Overall":
    #     # Total msg
    #     num_messages = df.shape[0]
    #     words = []
    #     for message in df['msg']:
    #         words.extend(message.split())
    #     return num_messages, len(words)
    # else:
    #     new_df = df[df['user'] == selected_user]
    #     num_messages = new_df.shape[0]
        
    #     words = []
    #     for message in new_df['msg']:
    #         words.extend(message.split())
    #     return num_messages, len(words)
    
def most_busy_users(df):
    x = df['user'].value_counts().head()
    new_df = round((df['user'].value_counts()/df.shape[0])*100, 2).reset_index().rename(columns={'user':"Name","count":"Percent"})
    return x, new_df

def create_wordcloud(selected_user, df):
    if selected_user != 'Overall':
        df =  df[df['user'] == selected_user]
        
    temp_df = df[df['user'] != "group notification"]
    temp_df = temp_df[temp_df['msg'] != "<Media omitted>"]
    
    def remove_stop_word(message):
        y = []
        for word in message.lower().split():
            if word not in stop_word:
                y.append(word)
        return " ".join(y)
        
    wc = WordCloud(width=500, height=500, min_font_size=10, background_color='white')
    temp_df['msg'] = temp_df['msg'].apply(remove_stop_word)
    df_wc = wc.generate(temp_df['msg'].str.cat(sep=' '))
    return  df_wc

def most_commen_word(selected_user, df):
    if selected_user != 'Overall':
        df =  df[df['user'] == selected_user]
        
    temp_df = df[df['user'] != "group notification"]
    temp_df = temp_df[temp_df['msg'] != "<Media omitted>"]
    
    words = []
    for message in temp_df['msg']:
        for word in message.lower().split():
            if word not in stop_word:
                words.append(word)
                
    most_commen_df = pd.DataFrame(Counter(words).most_common(20))
    
    return most_commen_df

def month_timeline(selected_user, df):
    if selected_user != 'Overall':
        df =  df[df['user'] == selected_user]
        
    timeline = df.groupby(['year','month_no','month']).count()['msg'].reset_index()
    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] +"-"+str(timeline['year'][i]))
        
    timeline['time'] = time
    
    return timeline