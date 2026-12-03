# 作業編號：HW11 | 姓名：陳柔安 | 學號：D1446332（執行時依 input 輸入完整學號）

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

BUDGET = 100 + S

# 測試一
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]

print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
total_cost = 0
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    cid = person["id"]
    cost = person["cost"]
    checked += 1
    i += 1

    if cid in sent_ids:
        status = "重複"
    elif person["unsubscribed"]:
        status = "已退訂"
    elif cost > remaining:
        status = "預算不足"
    else:
        status = "已發送"
        remaining -= cost
        total_cost += cost
        sent_ids.append(cid)

    print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))

unchecked = len(candidates) - checked
print("成功ID清單:", sent_ids)
print("總花費:", total_cost, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", unchecked)

# 測試二
MAX_SENDS = 4
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]

print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
total_cost = 0
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break
    person = candidates[i]
    cid = person["id"]
    cost = person["cost"]
    checked += 1
    i += 1

    if cid in sent_ids:
        status = "重複"
    elif person["unsubscribed"]:
        status = "已退訂"
    elif cost > remaining:
        status = "預算不足"
    else:
        status = "已發送"
        remaining -= cost
        total_cost += cost
        sent_ids.append(cid)

    print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))

unchecked = len(candidates) - checked
print("成功ID清單:", sent_ids)
print("總花費:", total_cost, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", unchecked)