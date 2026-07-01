import pandas as pd

# 1. 只读取列名（nrows=0 表示不读数据，极快）
train_schema = pd.read_csv('data/raw/tap_fun_train.csv', nrows=0)
test_schema = pd.read_csv('data/raw/tap_fun_test.csv', nrows=0)

print("="*50)
print(f"训练集列数: {len(train_schema.columns)}")
print(f"测试集列数: {len(test_schema.columns)}")
print(f"列数差值: {len(train_schema.columns) - len(test_schema.columns)}")
print("="*50)

# 2. 显示训练集最后 5 列
print("\n【训练集最后 5 列】")
for col in list(train_schema.columns)[-5:]:
    print(f"  - {col}")

# 3. 显示测试集最后 5 列
print("\n【测试集最后 5 列】")
for col in list(test_schema.columns)[-5:]:
    print(f"  - {col}")

# 4. 智能判断目标列
train_last = train_schema.columns[-1]
test_last = test_schema.columns[-1]

if len(train_schema.columns) == len(test_schema.columns) + 1:
    print(f"\n结论：训练集比测试集多 1 列，目标列极可能是：'{train_last}'")
else:
    print(f"\n训练集最后列: {train_last}")
    print(f"测试集最后列: {test_last}")

# 5. 读取 2 行数据预览（只显示前 3 列，避免刷屏）
print("\n【样例数据（前3列，共2行）】")
sample = pd.read_csv('data/raw/tap_fun_train.csv', nrows=2)
print(sample.iloc[:, :3])