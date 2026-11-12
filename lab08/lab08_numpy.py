import numpy as np
hours = np.arange(start=0,stop=22,step=3)
line = np.linspace(start=0,stop=1,num=5)
zeros = np.zeros(shape=6,)
unknown_table = np.full(shape=(2,3),fill_value=-1)
identity = np.eye(3)

print('Задание 1')
print('hours:', hours)
print('shape:', hours.shape)
print('ndim:', hours.ndim)
print('size', hours.dtipe)

print('Задание 2')
print('третий элемент:',hours[2])
print('последний элемент:',hours[-1])
print('2-5 элементы:',hours[1:5])
print('массив в обратном порядке:',hours[::-1])


temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print('Задание 3')
print('форма:'tempratures.shape)
print('число измерений:',temperatures.ndim)
print('число элементов:',temperatures.size)
print('значение из второй строки и третьего столбца:',tempratures.[1:2])
print(:)
