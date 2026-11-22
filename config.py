# -*- coding: utf-8 -*-
# 论文核心参数配置 (Table II)

# 1. 系统参数
N = 16                      # 卫星数量
M = 144                     # 地面小区数量
J = 14                      # 单星候选小区数
K_MAX = 4                   # 单星最大激活波束数
H = 515e3                   # 轨道高度 (515 km)
THETA_MIN = 40.0            # 最小仰角 (40°)
THETA_3DB = 3.0             # 波束 3 dB 宽度 (3°)
P_TOT_DBW = 34.0            # 单星总发射功率 (34 dBW)
G_MAX_T_DBI = 34.0          # 最大发射天线增益 (34 dBi)
B_TOT = 40e6                # 系统总带宽 (40 MHz)
N_RB = 80                   # 单波束资源块数量
F_C = 2e9                   # 载波频率 (2 GHz)
U_RANGE = (100, 500)        # 用户数量范围
R_RT_RANGE = (2, 10)        # RT 业务速率范围 (Mbps)
R_BULK_RANGE = (8, 40)      # BULK 业务速率范围 (Mbps)
L_P = 1000                  # 数据包大小 (bit)
T_SLOT = 2e-3               # 时隙长度 (2 ms)
ASSOC_PERIOD = 100          # 关联更新周期 (100 时隙)
T_TH_R = 40                 # RT 数据包生存时间 TTL (40 时隙)
T_NOISE = 300.0             # 噪声温度 (300 K)

# 2. 算法 1 (ISA) 参数
T_0 = 100.0                 # 初始温度
T_MIN = 1e-3                # 终止温度
RHO = 0.95                  # 降温系数
L_MAX = 100                 # 马尔可夫链长度

# 3. 算法 2 (MAPPO) 参数
NODE_FEAT_DIM = 5           # 节点特征维度 (4项业务状态 + 覆盖重叠度)
D_G = 8                     # GAT 隐藏层维度
HIDDEN_DIM = 128            # GRU 与全连接隐藏层维度
N_MB = 64                   # Mini-batch 大小
GAMMA = 0.99                # 折扣因子
LAMBDA_GAE = 0.95           # GAE 参数
EPS_CLIP = 0.2              # PPO 裁剪系数
EP = 1000                   # 训练回合数
ST = 128                    # 每回合时隙数
LR_ACTOR = 2e-4             # Actor 学习率
LR_CRITIC = 3e-4            # Critic 学习率
ALPHA = 0.7                 # 奖励吞吐量-时延权重
