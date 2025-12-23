import streamlit as st     #streamlitによってhtmlお得
#ブラウザ立ち上げ　　　　streamlit run 121.py
import pandas as pd
import altair as alt 


st.title("Webアプリ開発")  #h1と同じくらい
st.write('#折れ線グラフ')  #通常テキスト
a = [42,59,3,47,5,1978,126,268,23,1966]
st.line_chart(a)

st.title('予想収益シミュレーション')
st.sidebar.write('## 入力フォーム')
ad_cost = st.sidebar.slider('広告宣伝費（万円）', 1000, 9000)*1.0E+04
fix_cost = 1000*1.0E+4
cost = ad_cost + fix_cost
st.write(f'広告宣伝費: {ad_cost}')


max_profit = max(data_profit)
best_ad_cost = data_ad_cost[data_profit.index(max_profit)]
col1, col2, col3 = st.columns(3)   #左からカラムを作成するってこと
col1.metric("費用", f"{int(cost/1.0E+04)} 万円")      #metric()を使用することで、指標を表示することができるようになり、引数には第１引数は指標名、第２引数には指標の値を指定する
col1.metric("最適な広告投下費用", f"{best_ad_cost} 万円")
col2.metric("予想売上", f"{int(earnings/1.0E+04)} 万円")
col3.metric("予想利益", f"{int(profit/1.0E+04)} 万円", f"{profit_ratio} %")
col3.metric("予想最大利益", f"{int(max_profit/1.0E+04)} 万円")


df_earnigs = pd.DetaFrame()  #df_earnings という空のデータフレームを作成して、３つのデータを挿入している
df_earnigs['ad_cost'] = data_ad_cost   #ad_cost カラムに「広告宣伝費」のリスト data_ad_cost
df_earnigs['value'] = data_earnings    #value カラムに「予想売上」のリスト data_earnings
df_earnigs['indicator'] = '売上'        #ndicator カラムに「売上」という文字列

df_profit = pd.DetaFrame()  
df_profit['ad_cost'] = data_ad_cost   
df_profit['value'] = data_profot
df_profit['indicator'] = '利益' 

df = pd.concat([df_earnigs, df_profit])
df['value'] = df['value'] / 1.0e4

chart = (
    alt.Chart(df)
    .mark_line()
    .encode(
    alt.X('ad_cost', title='広告宣伝費 (万円)'),  #横軸=X軸に広告宣伝費 ad_cost をタイトルに「広告宣伝費（万円）」を設定
    alt.Y('value', title='売上 & 利益'),         #縦軸=Y軸に予想売上・予想利益の値が入っている value を指定し、縦軸のタイトルを「売上 & 利益 (万円)」と設定
    color = "indicator"                        #中に入っている値を元に色分けしたグラフを表示
    )
    .configure_axis(
    labelFontSize=12,
    titleFontSize=16,
    ).configure_legend(
    titleFontSize=12,
    labelFontSize=16,
    )
)

st.write("## 広告宣伝費に応じた予想売上・利益の推移")
st.altair_chart(chart, use_container_width=True)
