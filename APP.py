# 导入需要的库
import streamlit as st
import pandas as pd
import joblib

st.header('运用机器学习模型探索铁与铁蛋白的比值在心衰患者中死亡风险预测')
st.sidebar.header('Variable')
a = st.sidebar.number_input("NTproBNP(pg/mL)",value=7729,step=1)
b = st.sidebar.number_input("Age",value=60.66,step=0.01)
c = st.sidebar.number_input("TIBC(ug/dL)",value=170,step=1)
d = st.sidebar.number_input("Iron(ug/dL)",value=42,step=1)
e = st.sidebar.number_input("Si/Ft index",value=0.01,step=0.01)
f = st.sidebar.number_input("AST(IU/L)",value=187,step=1)
g = st.sidebar.selectbox("RASI", ("No","Yes"))
h = st.sidebar.selectbox("AF", ("No","Yes"))
i = st.sidebar.selectbox("CKD", ("No","Yes"))
j = st.sidebar.selectbox("DM", ("No","Yes"))

# 如果按下按钮
if st.button("Predict"):  # 显示按钮
    # 加载训练好的模型
    model = joblib.load("XGBoost.pkl")
    # 将输入存储DataFrame
    X = pd.DataFrame([[a,b,c,d,e,f,g,h,i,j]],
                     columns = ['NTproBNP(pg/mL)', 'Age', ' TIBC(ug/dL)', ' Iron(ug/dL)', 'Si/Ft index',
                                'AST(IU/L)', 'RASI', 'AF', 'CKD', 'DM'])
    X = X.replace(["No", "Yes"],
                  [0, 1])

    # 进行预测
    prediction = model.predict(X)[0]
    Predict_proba = model.predict_proba(X)[:, 1][0]
    # 输出预测结果
    if prediction == 0:
        st.subheader(f"模型预测结果为:  未死亡")
    else:
        st.subheader(f"模型预测结果为:  死亡")
    st.subheader(f"死亡概率为:  {'%.2f' % float(Predict_proba * 100) + '%'}")


