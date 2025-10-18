
# 📈 A股短线乖离率 + 缠论辅助分析工具

这是一个基于 **小手川隆25日乖离率** 与 **缠论趋势判断** 的 A股分析网页工具。

## 功能特色
- 自动获取A股历史数据（来自 [AKShare](https://akshare.xyz)）
- 计算25日均线与乖离率（BIAS25）
- 趋势斜率分析（判断短期上涨/下跌）
- 背驰信号提示（顶背驰/底背驰）
- 图表可视化（K线 + MA25 + BIAS）

## 快速本地运行
```bash
pip install -r requirements.txt
streamlit run bias_cantian_app.py
```
浏览器会自动打开：[http://localhost:8501](http://localhost:8501)

## 云端部署（Streamlit Cloud）
1. 登录 [https://share.streamlit.io](https://share.streamlit.io)
2. 连接你的 GitHub 仓库
3. 选择这个项目部署即可
