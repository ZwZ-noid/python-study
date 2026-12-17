import os   # 导入模组


wenjianjia = "D:\\PythonStudy\\PythonStudyProject\\批量重命名"   # 定义路径拿变量接收

for file in os.listdir(wenjianjia): # 遍历wenjianjia变量下的所有文件
    if file.endswith(".txt"):   # 判断file的结尾是否为.txt 如果是 执行下列代码
        new_file = "ZwZ_" + file  # 重命名文件，添加"ZwZ_"前缀 并未更改 将新名称赋值给new_file
        # new_file = file.replace("ZwZ_", "")  # 去掉文件名中的"ZwZ_"  同上
        old_path = os.path.join(wenjianjia, file)   # 拼接旧路径
        new_path = os.path.join(wenjianjia, new_file)   # 拼接新路径
        os.rename(old_path, new_path)   # 批量改名
        print(file, "->", new_file) # 结果可视化