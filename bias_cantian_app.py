
import streamlit as st
import akshare as ak
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="A股短线乖离率 + 缠论辅助分析", layout="wide")

st.title("📈 A股短线乖离率 + 缠论辅助分析工具")
st.markdown("结合**小手川隆的25日乖离率策略**与**缠论趋势结构**，快速评估个股短线状态。")

code = st.text_input("请输入股票代码（如：600519、000858、300750）", value="600519")
btn = st.button("开始分析")

if btn:
    try:
        df = ak.stock_zh_a_hist(symbol=code, period="daily", adjust="qfq")
        df.columns = ["date", "open", "close", "high", "low", "volume", "amount"]
        df["MA25"] = df["close"].rolling(window=25).mean()
        df["BIAS25"] = (df["close"] - df["MA25"]) / df["MA25"] * 100

        df["MA25_slope"] = df["MA25"].diff(5)
        latest = df.iloc[-1]
        bias = latest["BIAS25"]
        slope = latest["MA25_slope"]

        # 趋势判断
        trend = "⬆️ 上升" if slope > 0 else "⬇️ 下降"
        # 背驰判断
        if bias > 8:
            back = "❌ 顶背驰风险"
        elif bias < -8:
            back = "✅ 底背驰信号"
        else:
            back = "无明显背驰"

        st.subheader(f"📊 {code} 分析结果")
        st.write(f"""
        - 日期：{latest['date']}
        - 收盘价：{latest['close']:.2f}
        - 25日均线：{latest['MA25']:.2f}
        - 乖离率(BIAS25)：{bias:.2f}%
        - 趋势判断：{trend}
        - 背驰判断：{back}
        """)

        # 绘图
        fig = go.Figure()
        fig.add_trace(go.Candlestick(x=df["date"], open=df["open"], high=df["high"],
                                     low=df["low"], close=df["close"], name="K线"))
        fig.add_trace(go.Scatter(x=df["date"], y=df["MA25"], line=dict(color='orange', width=1.5), name="MA25"))
        fig.update_layout(title="价格与MA25走势", xaxis_rangeslider_visible=False, template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)

        st.line_chart(df.set_index("date")["BIAS25"], height=200)

        st.success("✅ 分析完成！你可以修改股票代码再次运行。")

    except Exception as e:
        st.error(f"获取数据失败，请检查股票代码或网络连接。错误信息：{e}")
