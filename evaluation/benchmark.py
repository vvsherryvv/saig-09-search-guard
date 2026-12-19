import httpx

client = httpx.Client(base_url="http://127.0.0.1:8070", trust_env=False, timeout=90)
imgs = [f"/sample_data/{k}/{i:02}.png" for k in "ab" for i in range(1, 17)]


def run(mode, q):
    r = (
        client.post("/search", json=dict(mode=mode, query=q, images=imgs))
        .raise_for_status()
        .json()
    )
    return sorted(range(32), key=lambda i: -r["scores"][i])


for i, q in enumerate(
    "红外套黑背包 黄色行李箱 绿色电动车 粉色雨伞 橙色背包 绿色长裙 黄色雨衣 蓝色雨伞 白狗 纸箱 棕色皮箱".split()
):
    truth = set(range(i, 16, 4)) if i < 4 else {[16, 18, 20, 25, 30, 31, 19][i - 4]}
    assert truth.intersection(run("文字", q)[:5]), q
print("09 Top-5: 11/11")
