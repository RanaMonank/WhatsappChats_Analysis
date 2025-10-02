import re
import pandas as pd

def preprocess(data):
    pattern = "\d{1,2}\/\d{1,2}\/\d{2,4},\s\d{1,2}:\d{2}\s-\s"
    message = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data)
    
    df = pd.DataFrame({'user_msg': message, 'msg_dates': dates})
    df['msg_dates'] = pd.to_datetime(df['msg_dates'], format="%m/%d/%y, %H:%M - ")
    df.rename(columns={'msg_dates':'date'}, inplace=True)
    
    users = []
    msg = []
    for message in df['user_msg']:
        entry =re.split('([\w\W]+?):\s', message)
        if entry[1:]:
            users.append(entry[1])
            msg.append(entry[2])
        else:
            users.append('group notification')
            msg.append(entry[0])
            
    df['user'] = users
    df['msg'] = msg
    df.drop(columns=['user_msg'], inplace=True)
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['hours'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute
    df['month_no'] = df['date'].dt.month
    
    return df