import streamlit  as st

st.title("🐱宠物 十二-数字档案")
st.header("🏷基础信息")
st.text("品种：狸花猫")
st.text("年龄|性别：1岁10个月|女")
st.text("婚姻状态：单身")
st.subheader("身体情况")
st.text("疫苗✅    绝育✅    体型肥胖❌")
st.subheader("技能矩阵")
c1,c2,c3=st.columns(3)
c1.metric(label="熟悉指令", value="66%", delta="中等")
c2.metric(label="胃口好不挑食", value="95%", delta="优秀")
c3.metric(label="警惕性高", value="76%", delta="良好")
st.subheader("猫咖打工反馈",help="打分情况")
import pandas as pd

data = {
    '工作状态':[92, 82, 66, 77],
    '店员反馈':[85, 89, 62, 80],
    '客人反馈':[91, 90, 71, 79],
}
index = pd.Series(['01月', '02月', '03月', '04月'], name='月份')
df = pd.DataFrame(data, index=index)

st.write(df)
