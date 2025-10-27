import streamlit as st

st.set_page_config(page_title='视频网站',page_icon='🎥')

video_url=[
   {
    'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/15/49/33146144915/33146144915-1-192.mp4?e=ig8euxZM2rNcNbNVnWdVhwdlhbdHhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&og=ali&deadline=1761302441&mid=0&os=cosovbv&oi=771356656&uipk=5&trid=02ca48b88e434b73b7761cb96b1221ah&nbs=1&platform=html5&gen=playurlv3&upsig=78db891c77546d7cad7732a46ea08b9a&uparams=e,og,deadline,mid,os,oi,uipk,trid,nbs,platform,gen&bvc=vod&nettype=0&bw=1673743&dl=0&f=h_0_0&agrr=1&buvid=&build=0&orderid=0,1',
    'title':'🧽海绵宝宝解说',
    'episode':'1',
    'authors':'创作者：派总很强',
    'synosis':'派总嘴里有颗淘气的乳牙🦷，每次发脾气都会让嘴巴剧痛不已！'
    },
    
   {
    'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/44/86/831898644/831898644-1-208.mp4?e=ig8euxZM2rNcNbNgnWdVhwdlhbNHhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&nbs=1&oi=771356656&deadline=1761302692&os=cosovbv&platform=html5&mid=0&uipk=5&gen=playurlv3&og=cos&trid=93eda2e09ead4b8ebfda72a79f5f5c0h&upsig=621d15c4656e990798c7b1da35f52466&uparams=e,nbs,oi,deadline,os,platform,mid,uipk,gen,og,trid&bvc=vod&nettype=0&bw=1835106&buvid=&build=0&dl=0&f=h_0_0&agrr=1&orderid=0,1',
    'title':'🧽海绵宝宝解说',
    'episode':'2',
    'authors':'创作者：歆尘电影',
    'synosis':'古代海绵宝宝遇到火种🔥，开启烧烤之路大吃特吃！'
    },
   
    {
     'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/02/77/816777702/816777702-1-208.mp4?e=ig8euxZM2rNcNbNHhWdVhwdlhbe1hwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&oi=771356656&nbs=1&platform=html5&uipk=5&trid=9cf37247a50f47e59d57763656a6a23h&gen=playurlv3&os=cosovbv&og=hw&mid=0&deadline=1761302950&upsig=338ab769cf4cd4ef12259416a75be8f1&uparams=e,oi,nbs,platform,uipk,trid,gen,os,og,mid,deadline&bvc=vod&nettype=0&bw=2330652&agrr=1&buvid=&build=0&dl=0&f=h_0_0&orderid=0,1',
     'title':'🧽海绵宝宝解说',
     'episode':'3',
     'authors':'创作者：沫子瞪片',
     'synosis':'🦀蟹老板开除了海绵宝宝，其他店的老板抢着要！'
     }]

if 'ind' not in st.session_state:
    
    st.session_state['ind']=0

st.title(video_url[st.session_state['ind']]['title']+'-第'+video_url[st.session_state['ind']]['episode']+'集')
st.subheader(video_url[st.session_state['ind']]['authors'])
st.text(video_url[st.session_state['ind']]['synosis'])
st.video(video_url[st.session_state['ind']]['url'])

c1,c2,c3=st.columns(3)

def play(arg):
    
    st.text(arg)

    st.session_state['ind']=int(arg)-1

for i in range(len(video_url)): 
    st.button('第'+str(i+1)+'集',use_container_width=True,on_click=play,args=([i]))

