import akshare as ak
import pandas as pd

# 证券数据
# 已集成 免费： akshare baostock pandas pandas_datareader 量化，部分需积分：JoinQuant

# 获取A股所有上市公司的代码和名称
stock_info_a_code_name_df = ak.stock_info_a_code_name()

# 打印结果，查看数据框中的内容
print(stock_info_a_code_name_df)
