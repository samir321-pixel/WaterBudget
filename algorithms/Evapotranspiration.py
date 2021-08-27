class EvapoTranspiration:
    __mean_temperature_list=list()
    __evapolist=list()
    __heat_index_list=list()
    __PET_zero=list()
    __PET_latitude=list()
    __K_CONSTANT_LIST=list()
    __annual_temp_efficiency_index=float()
    __CONSTANT_EXPONENT=float()
    __heat_index=float()
    
    def __init__(self):
        self.__mean_temperature_list=list()
        self.__evapolist=list()
        self.__heat_index_list=list()
        self.__PET_zero=list()
        self.__PET_latitude=list()
        self.__K_CONSTANT_LIST=list()
        self.__annual_temp_efficiency_index=float()
        self.__CONSTANT_EXPONENT=float()
        self.__heat_index=float()
        
    def __constantCalculation(self,annual_temp_efficiency_index):
        self.__annual_temp_efficiency_index=annual_temp_efficiency_index
        self.__CONSTANT_EXPONENT=((0.000000675*(self.__annual_temp_efficiency_index**3))-(0.0000771*(self.__annual_temp_efficiency_index**2))+(0.01792*(self.__annual_temp_efficiency_index)+0.49239))
        return self.__CONSTANT_EXPONENT
    
    def __annualTempEfficiencyIndex(self,heat_index_list):
        self.__heat_index_list=heat_index_list
        sumation=0.0
        for heatIndex in self.__heat_index_list:
            sumation=sumation+heatIndex
        self.__annual_temp_efficiency_index=sumation
        return self.__annual_temp_efficiency_index
    
    def __heatIndexCalculation(self,mean_temp_list):
        self.__mean_temperature_list=mean_temp_list
        for temperature in self.__mean_temperature_list:
            self.__heat_index=((temperature/5)**1.514)
            self.__heat_index_list.append(self.__heat_index)
        return self.__heat_index_list
    
    def __potentialEvapotranspirationZero(self,mean_temperature_list,annual_temp_efficiency_index,constant_exponent):
        self.__mean_temperature_list=mean_temperature_list
        self.__CONSTANT_EXPONENT=constant_exponent
        self.__annual_temp_efficiency_index=annual_temp_efficiency_index
        for each_month_temp in self.__mean_temperature_list:
            pet_zero=(1.6*(((10*each_month_temp)/self.__annual_temp_efficiency_index)**self.__CONSTANT_EXPONENT))
            self.__PET_zero.append(pet_zero)
        return self.__PET_zero
    
    def __potentialEvapotranspirationLatitude(self,K_constant,pet_zero):
        PET_latitude=((K_constant*pet_zero))
        return PET_latitude
    
    def __kConstantCalculation(self):
        self.__K_CONSTANT_LIST=[0.92,0.96,1.00,1.05,1.09,1.11,1.10,1.07,1.02,0.98,0.93,0.91]
        return self.__K_CONSTANT_LIST
    
    def PotentialEvapoTranspiration(self,mean_temp_list):
        self.__mean_temperature_list=mean_temp_list
        self.__heat_index_list=self.__heatIndexCalculation(self.__mean_temperature_list)
        self.__annual_temp_efficiency_index=self.__annualTempEfficiencyIndex(self.__heat_index_list)
        self.__CONSTANT_EXPONENT=self.__constantCalculation(self.__annual_temp_efficiency_index)
        self.__PET_zero=self.__potentialEvapotranspirationZero(self.__mean_temperature_list,self.__annual_temp_efficiency_index,self.__CONSTANT_EXPONENT)
        self.__K_CONSTANT_LIST=self.__kConstantCalculation()
        for i in range(0,12):
            k_constant=self.__K_CONSTANT_LIST[i]
            pet_zero=self.__PET_zero[i]
            self.__PET_latitude.append((self.__potentialEvapotranspirationLatitude(k_constant, pet_zero)*10))
        return self.__PET_latitude