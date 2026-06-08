# # #聚客：Anny
# class Animal:
#     def speak(self):#说话
#         print("Animal speaking")
# #
# class Dog(Animal):  # Dog 继承自 Animal
#     def speak(self):  # 覆盖父类的方法
#         print("Woof!")
#
# # 创建对象
# dog = Dog()
# dog.speak()  # 输出 "Woof!"
#
# #子类中有同名方法，会覆盖掉父类的方法，---方法重写
#
#
# class Cat(Animal):
#     def speak(self):
#         print("Meow!")
#
# animals = [Dog(), Cat()] #动物列表，一个dog对象，一个cat对象
# for animal in animals:
#     animal.speak()  # 不同的对象调用同一方法，表现不同的行为
import random

# from abc import ABC, abstractmethod  #抽象方法的装饰器
#
# class Shape(ABC):  # 抽象类
#     @abstractmethod
#     def area(self):  # 抽象方法，子类必须实现它
#         pass
#
# class Circle(Shape):#圆形
#     def __init__(self, radius):
#         self.radius = radius
#
#     def area(self):
#         return 3.14 * self.radius * self.radius
#
# circle = Circle(5)#创建一个半径为5的圆
# print(circle.area())  # 输出圆的面积









# class MyClass:
#     @classmethod
#     def class_method(cls): #不需要创建对象就能够调用
#         print("This is a class method.")
#
#     @staticmethod
#     def static_method():#self cls    跟类有关系但不依赖
#         print("This is a static method.")
#
# MyClass.class_method()  # 通过类调用类方法
# MyClass.static_method()  # 通过类调用静态方法


import pandas as pd
# s = pd.Series([90,85,100],index=['张三','李四','王五'])
# print(s)
# #像一个带标签的列表，index标签，数据

#key---value
# data = {
#     '姓名':['张三','李四','王五'],
#     '语文':[90,85,100],
#     '数学':[95,80,90]
# }
# df = pd.DataFrame(data)
# print(df)



# df2 = pd.read_csv('scores.csv')
# df2.head()
# df2.info()
# print(df2['语文'])
# print(df2)


#功能	用法
# 读取CSV	pd.read_csv()
# 取列	df['列名']
# 取行	df.loc[] 或 df.iloc[]
# 新增列	df['新列'] = ...
# 筛选	df[条件]
# 统计	mean() / max() / describe()

# 课后作业：自己建一个成绩表csv文件，练习一下

# import pandas as pd
# df = pd.DataFrame({'Age': [24, 27, 22], 'Name': ['Alice', 'Bob', 'Charlie']})
# filtered_df = df[df['Age'] > 24]
# print(filtered_df)

# df = pd.DataFrame({'Age': [24, None, 22], 'Name': ['Alice', 'Bob', 'Charlie']})
# df.fillna(25, inplace=True)
# print(df)




#----------------------------numpy------------------------
import numpy as np
# a = np.array([1,2,3])
# print(a)
#
# # arange--数组：range函数整数序列  range(5)=range(0,5)
# b = np.arange(5)
# print(b)

# random.randint
# c = np.random.randint(1,10,size=(2,3))#2行3列随机整数矩阵
# print(c)
#
# print(c.shape)#显示数组的行列结构
# print(c.dtype)
#reshape--不改变数据重组结构，数据预处理
# print(c.reshape(3,2))

#索引及切片
# a = np.array([[10,20,30],
#               [40,50,60]])
# print(a[0,1]) #行 列
# print(a[:,2])
#
# #布尔索引
# a = np.array([85,92,74,61])
# print(a[a>80])

#数组运算--广播机制
# x = np.array([1,2,3])
# y = np.array([10,20,30])
# # print(x+y)
# # print(x*2)
#
# z = np.array([[1,2,3],
#              [4,5,6]])
# print(z+x)


#统计函数
scores= np.array([[802,90,100],
                  [70,85,95]])
print(np.sum(scores))#总和
print(np.mean(scores,axis=0))#【平均值
