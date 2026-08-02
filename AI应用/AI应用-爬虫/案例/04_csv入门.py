import csv
# 写
# with open("csv_data/01.csv","w",encoding="utf-8") as f:                                   
#     f.write("姓名,年龄,性别\n")                                                           
#     f.write("小王,18,男\n")                                                               
#     f.write('小美,19,"男,女"\n') # csv认准双引号                                          
                                                                                            
# 读                                                                                        
# with open("csv_data/01.csv","r",encoding="utf-8") as f:                                   
#     for line in f:                                                                        
#         print(line.strip())                                                               
                                                                                            
# 方法2：使用csv标准库                                                                      
with open("csv_data/02.csv","w",encoding="utf-8") as f:                                     
    writer = csv.DictWriter(f,fieldnames=["姓名","年龄","性别","爱好"])                     
    writer.writeheader() # 写入表头                                                         
    writer.writerow({"姓名":"小王","年龄":"18","性别":"男","爱好":"篮球"})                  
    writer.writerow({"姓名":"小美","年龄":"19","性别":"女","爱好":"唱歌"})                  
    writer.writerow({"姓名":"张三","年龄":"20","性别":"男","爱好":"游泳"})                  
    writer.writerow({"姓名":"李四","年龄":"21","性别":"女","爱好":"画画"})                  
    writer.writerow({"姓名":"王五","年龄":"22","性别":"男","爱好":"编程"})

# 读
with open("csv_data/02.csv","r",encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)