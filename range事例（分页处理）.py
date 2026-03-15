#生成网络坐标
rows,cols = 3,4
grid = [(x,y)for x in range(rows) for y in range(cols)]
#分页处理
page_size = 10
total_items = 95
for page in range(0,total_items,page_size):
    start = page
    end = min(page+total_items,page_size)
    print(f'处理第{page//page_size+1}页：{start}-{end}')
