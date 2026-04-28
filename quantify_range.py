# akshare 股票数据-数据字典 接口文档
# https://akshare.akfamily.xyz/data/stock/stock.html#id14
# 获取指定条件的股票代码

import akshare as ak
import pandas as pd

# 获取A股主板的全部股票代码及基本信息
stock_df = ak.stock_zh_a_spot_em()

# 筛选条件
pe_ratio_min, pe_ratio_max = 20, 50  # 动态市盈率在20到50之间
market_cap_min, market_cap_max = 8e9, 5e10  # 流值在80亿到500亿之间（单位：元）
price_min, price_max = 10, 80  # 当前股票价格在10元到80元之间

# 筛选符合条件的股票（注意：这里的字段名需要根据实际数据情况进行调整）
# 你可能需要从其他数据源（如财务报表）获取相关数据，并在这里进行合并筛选。
# 以下代码仅基于可直接从AKShare获取的字段进行筛选。
filtered_df = stock_df[
    (stock_df['市盈率-动态'] >= pe_ratio_min) &
    (stock_df['市盈率-动态'] <= pe_ratio_max) &
    (stock_df['流通市值'] >= market_cap_min) &
    (stock_df['流通市值'] <= market_cap_max) &
    (stock_df['最新价'] >= price_min) &
    (stock_df['最新价'] <= price_max)
]

# 1. 从财务报表数据源获取每个股票的历史盈利数据。
# 2. 计算每个股票最近5年的盈利增长率。
# 3. 将计算结果合并到当前的数据框中，并再次进行筛选。
# 由于这是一个复杂的步骤，并且需要额外的数据源，因此在这里不进行详细展示。

# 输出符合条件的股票代码
filtered_stock_codes = filtered_df['代码'].tolist()
print("符合条件的股票代码：", filtered_stock_codes)



# 定义一个方法，接受一个参数x
def my_method(symbol_code):
    # 在方法内部，可以使用传入的参数x
    # print(f"你传入的参数是: {symbol_code}")

    profit_growth_years = 0.2 # 年利润同比增长20%以上
    # 遍历股票代码，传参
    stock_financial_abstract_ths_df = ak.stock_financial_abstract_ths(symbol=symbol_code, indicator="按报告期")
    # print(stock_financial_abstract_ths_df)

    percentage_list = stock_financial_abstract_ths_df['净利润同比增长率']

    # 使用切片操作截取列表的最后5个元素
    last_5_elements = percentage_list[-5:]
    # print(percentage_list)

    profit = True
        
    # 遍历列表，并获取每个对象的'attribute'属性
    for percentage_str1 in last_5_elements:
        # print('------------------------------------')
        # print(percentage_str1)  # 输出对象的属性

        if(percentage_str1 == False):
            profit = False
            continue
        
        percentage1 = float(percentage_str1.strip('%')) / 100
        if(percentage1 < profit_growth_years):
            profit = False
            
    if(profit):
        # print(symbol_code)
        return symbol_code

fit_list = []
for cur_code in filtered_stock_codes:
    # 调用方法，并传递一个参数
    filter_code = my_method(cur_code)
    if(filter_code != None):
        fit_list.append(filter_code)
        print(filter_code)
# print(my_method('000733'))
# print(fit_list)