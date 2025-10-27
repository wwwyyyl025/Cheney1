import streamlit as st

use_container_width=True

from datetime import datetime, timedelta

st.set_page_config(page_title="个人简历生成器", page_icon="", layout="wide")

st.title('🎨个人简历生成器')
st.text('使用Streamlit创建您的个性化简历')

a1,a2=st.columns([1,2])

with a1:
    st.subheader('个人信息表单')
    name=st.text_input('姓名')
    work=st.text_input('职位')
    tel=st.text_input('电话')
    Email=st.text_input('邮箱')
    date=st.date_input('出生日期',value=None)
    sex=st.text('性别')
    b1,b2,b3=st.columns(3)
    with b1:
        check_1=st.checkbox('男',value=True)
    with b2:    
        check_2=st.checkbox('女')
    with b3:
        check_3=st.checkbox('其他')

    def my_format_func(option):
        return f'{option}'
    degree=st.selectbox('学历',['高中','专科','本科','硕士','博士'],format_func=my_format_func,index=2)
    if degree=='高中':
        st.write('你的学历是**高中**')
    if degree=='本科':
        st.write('你的学历是**本科**')
    elif degree=='专科':
        st.write('你的学历是**硕士**')
    else:
        st.write('你的学历是**博士**')

    options_1=st.multiselect(
        '语言能力',
       ['中文','英语','德语','法语','俄罗斯语','意大利语'])
       
    

    options_2=st.multiselect(
    '技能(可多选)',
    ['python','java','HTML/CSS','数据分析','机器学习','深度学习'],
    format_func=my_format_func,
    )

    from datetime import datetime,time
    st.text("工作经验(年)")
    year=st.slider('',0,60,4)

    st.text("期望薪资范围(元)")
    values=st.slider(
        '',5000,50000,(6000,8000))
    
    Jianjie=st.text_area(label='个人简历:',placeholder='请简要介绍您的专业背景、职业目标和个人特点')
    w1=st.time_input('每日最佳联系时间段')
    uploaded_img=st.file_uploader("上传个人照片",type=["jpg","jpeg","png","gif"])
    if uploaded_img is not None:
        img=Image.open(uploaded_img)
    

    
with a2:
    st.subheader('简历实时预览')
    c1,c2=st.columns(2)
    with c1:
        
        st.write('职位:',work)
        st.write('电话:',tel)
        st.write('邮箱:',Email)
        st.write('出生日期:',date)

    with c2:
        st.write('性别:',sex)
        st.write('学历:',degree)
        s=''
        for yuyan in options_1:
            s=s+yuyan
        st.write('语言能力：',options_1)
        st.write('技能：',options_2)
        st.write('工作经验：',year)
        st.write('期望薪资：',values)
        st.write('最佳联系时间:',w1)
        
       










