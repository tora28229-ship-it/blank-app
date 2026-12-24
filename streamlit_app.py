import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
st.write("最初の第IPPON")
import random
import streamlit as st

st.set_page_config(page_title="年末ジャンボ2026 シミュレーター", page_icon="🎫", layout="centered")

st.title("🎫 年末ジャンボ2026 排出シミュレーター")
st.caption("第1134回 全国自治宝くじ（1枚300円 / 23ユニット・4億6,000万枚基準）")

# 2026年 年末ジャンボ宝くじの賞金と本数（23ユニット・計460,000,000枚）
TOTAL_TICKETS = 460_000_000
PRICE_PER_TICKET = 300
MAX_BUDGET = 1_000_000
MAX_TICKETS = MAX_BUDGET // PRICE_PER_TICKET  # 3,333枚 (999,900円)

PRIZES = [
    ("1等", 700_000_000, 23),
    ("1等前後賞", 150_000_000, 46),
    ("1等組違い賞", 100_000, 4_577),
    ("2等", 100_000_000, 23),
    ("3等", 10_000_000, 46),
    ("4等", 1_000_000, 1_380),
    ("5等", 10_000, 1_380_000),
    ("6等", 3_000, 4_600_000),
    ("7等", 300, 46_000_000),
]

winning_total = sum(count for _, _, count in PRIZES)
lose_count = TOTAL_TICKETS - winning_total

# 抽選用のリストと重み（本数）を作成
labels = [name for name, _, _ in PRIZES] + ["ハズレ"]
amounts = {name: prize for name, prize, _ in PRIZES}
amounts["ハズレ"] = 0
weights = [count for _, _, count in PRIZES] + [lose_count]

# 購入枚数の選択（最大100万円分＝3,333枚）
st.subheader("購入設定")
num_tickets = st.slider(
    "購入枚数を選択（1枚300円 / 最大100万円分）",
    min_value=1,
    max_value=MAX_TICKETS,
    value=100,
    step=1,
)
cost = num_tickets * PRICE_PER_TICKET
st.write(f"購入金額: **{cost:,} 円**（{num_tickets:,} 枚）")

# 抽選ボタン
if st.button("🎲 抽選を実行する", type="primary", use_container_width=True):
    results = random.choices(labels, weights=weights, k=num_tickets)

    # 等級ごとの集計
    counts = {label: 0 for label in labels}
    for r in results:
        counts[r] += 1

    total_prize = sum(counts[label] * amounts[label] for label in labels)
    lose_tickets = counts["ハズレ"]
    lost_amount = lose_tickets * PRICE_PER_TICKET  # ハズレくじの購入金額
    profit = total_prize - cost                    # 利潤（当選金額 - 購入金額）
    return_rate = (total_prize / cost) * 100       # 回収率

    st.divider()
    st.subheader("📊 抽選結果")

    col1, col2, col3 = st.columns(3)
    col1.metric("当選金額合計", f"{total_prize:,} 円")
    col2.metric("外れた金額（ハズレ分）", f"{lost_amount:,} 円", f"{lose_tickets:,} 枚")
    col3.metric(
        "利潤（収支）",
        f"{profit:+,} 円",
        f"回収率 {return_rate:.1f}%",
        delta_color="normal",
    )

    st.subheader("📝 等級別内訳")
    rows = []
    for name, prize, _ in PRIZES:
        c = counts[name]
        rows.append({
            "等級": name,
            "1本あたり賞金": f"{prize:,} 円",
            "当選本数": f"{c:,} 本",
            "合計金額": f"{c * prize:,} 円",
        })
    rows.append({
        "等級": "ハズレ",
        "1本あたり賞金": "0 円",
        "当選本数": f"{lose_tickets:,} 枚",
        "合計金額": "0 円",
    })
    st.dataframe(rows, use_container_width=True, hide_index=True)

with st.expander("2026年 年末ジャンボの確率データを見る"):
    spec_rows = []
    for name, prize, count in PRIZES:
        prob = (count / TOTAL_TICKETS) * 100
        spec_rows.append({
            "等級": name,
            "当せん金": f"{prize:,} 円",
            "本数（23ユニット）": f"{count:,} 本",
            "確率": f"{prob:.6f} %",
        })
    st.dataframe(spec_rows, use_container_width=True, hide_index=True)
