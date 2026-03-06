import math
import matplotlib.pyplot as mp 


class octagon:

    def __init__(
            self,
            storona
            ):  
        self.storona = storona
        self.ugol = 2*3.14/8 
        self.k= 1+2**(1/2) 

    def opis (self): 
        R1 = self.storona/((2-2**(1/2))**(1/2)) #формула для радиуса описанной окружности
        print(f"радиус описанной окружности:",{R1})
        S1 = (3.14 * (R1**2)) #нахождение площади описанной окружности
        print(f"площадь описанной окружности:",{S1})
    
    def vpis (self): 
        R2 = self.storona/(2*(2**(1/2)-1)) # формула для радиуса вписанной окружности
        print(f"радиус вписанной окружности:",{R2})
        S2 = (3.14 * (R2**2)) #нахождение площади вписанной окружности
        print(f"площадь вписанной окружности:",{S2})

    def perim(self):
        P=self.storona*8 #формула для периметра
        print(f"периметр октагона:",{P})

    def square (self):
        S3=2*self.storona**2*self.k #формула для площади
        print(f"площадь октагона:",{S3})
    

    def draw_oct(self):
        R1 = self.storona/((2-2**(1/2))**(1/2)) #формула для радиуса описанной окружности
        R2 = self.storona/(2*(2**(1/2)-1)) #формула для радиуса вписанной окружности
        fig, ax = mp.subplots(figsize=(20, 20))  #создаём график и оси https://sky.pro/wiki/media/vyvod-grafikov-matplotlib-v-ipython-notebook/?ysclid=mm9cqmp1o2691985824
        ax.set_aspect('equal') #Установка равного соотношения сторон https://external.software/archives/23129?ysclid=mm9d3ggkuj475114572
        #создаём списки для восьми вершин
        x = [R1 * math.cos(i * self.ugol) for i in range(8)] 
        y = [R1 * math.sin(i * self.ugol) for i in range(8)] 
        #чтобы смыкались последние точки добавляет точку в конец списка
        x.append(x[0])  
        y.append(y[0])
        ax.plot(x,y,color='green',markersize=8) #делаем октагон зеленым
        circle_out = mp.Circle((0, 0), R1, color='red', fill=False, label="описанная окружность" ) #создаем описанную окружность красным  без заливки
        ax.add_patch(circle_out)#добавляет на график
        circle_in = mp.Circle((0, 0), R2, color='blue', fill=False, label="вписанная окружность" ) #создаем вписанную окружность синим  без заливки
        ax.add_patch(circle_in)#добавляет на график
        mp.legend() #добавляем обозначения цветов
        mp.show() #выводим сам график

    def __del__(self): #деструктор
        print("удалено")