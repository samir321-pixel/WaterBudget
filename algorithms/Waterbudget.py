class WaterBudget :
    
    __actual_prec_list=list()
    __storagelist=list()
    __changeStoragelist=list()
    __actualEvapoList=list()
    __deficiencyList=list()
    __surplusList=list()
    __finalResultlist=list()
    __totalbudgetlist=list()
    __storage=100.00
    __changeStorage=0
    def __init__(self):
        self.__actual_prec_list=list()
        self.__storagelist=list()
        self.__changeStoragelist=list()
        self.__actualEvapoList=list()
        self.__deficiencyList=list()
        self.__surplusList=list()
        self.__finalResultlist=list()
        self.__totalbudgetlist=list()
        self.__storage=100.00
    __changeStorage=0
    
    def actualPrecipitation(self,prec_list,evap_list):
        for i in range(0,12):
            temp=prec_list[i]-evap_list[i]
            self.__actual_prec_list.append(temp)
        return self.__actual_prec_list
    
    def waterStorage(self,actual_prec_list):
        self.__actual_prec_list=actual_prec_list
        for prec in self.__actual_prec_list:
            if self.__storage >= abs(prec) and prec < 0 :
                self.__storage = self.__storage - abs(prec)
                self.__changeStorage = prec
                self.__storagelist.append(self.__storage)
                self.__changeStoragelist.append(self.__changeStorage)
            elif self.__storage == 0 and prec < self.__storage : 
                self.__changeStorage = 0
                self.__storage = 0
                self.__storagelist.append(self.__storage)
                self.__changeStoragelist.append(self.__changeStorage)
            elif self.__storage < abs(prec) and prec < 0 :
                self.__changeStorage = -self.__storage 
                self.__storage = 0 
                self.__storagelist.append(self.__storage)
                self.__changeStoragelist.append(self.__changeStorage)
            elif self.__storage == 0 and prec > 0 :
                self.__storage = self.__storage + prec
                if self.__storage > 100 :
                    self.__storage = 100
                    self.__changeStorage =100
                else :
                    self.__changeStorage = prec
                self.__storagelist.append(self.__storage)
                self.__changeStoragelist.append(self.__changeStorage)
            elif self.__storage == 100 and prec > 0 :
                self.__storage = 100
                self.__changeStorage = 0 
                self.__storagelist.append(self.__storage)
                self.__changeStoragelist.append(self.__changeStorage)
            elif prec > 0 and self.__storage < 100  and self.__storage > 0 and prec < 100 : 
                if self.__storage+prec > 100 :
                    self.__changeStorage = 100 - self.__storage
                    self.__storage = 100
                else :
                    self.__storage = self.__storage + prec
                    self.__changeStorage = prec
                self.__storagelist.append(self.__storage)
                self.__changeStoragelist.append(self.__changeStorage)
        return self.__storagelist,self.__changeStoragelist
    
    def actualEvapotraspiration(self,preclist,evapolist,storagelist):
        self.__storagelist = storagelist
        for index in range(0,12) :
            if self.__storagelist[index] == 0.0 :
                self.__actualEvapoList.insert(index,preclist[index]+self.__storagelist[index - 1])
            else :
                self.__actualEvapoList.insert(index,evapolist[index])
        return self.__actualEvapoList
    
    def deficiency(self,storagelist,evapolist,actualevapolist):
        for index in range(0,12) :
            if storagelist[index] == 0 :
                self.__deficiencyList.insert(index,(evapolist[index] - actualevapolist[index] ))
            else :
                self.__deficiencyList.insert(index,0)
        return self.__deficiencyList
    
    def surplus(self,actual_preclist,storagelist):
        for index in range(0,12) :
            if storagelist[index] == 100 :
                self.__surplusList.insert(index,actual_preclist[index])
            else :
                if storagelist[index] == 0 :
                    self.__surplusList.insert(index,-1)
                else :
                    self.__surplusList.insert(index,0)
        return self.__surplusList
    
    def totalBudget(self,preclist,evapolist,deficiencylist,surpluslist):
        surplusTot=0
        precTot=sum(preclist)
        evapoTot=sum(evapolist)
        deficitTot = sum(deficiencylist)
        for i in range(0,12) :
            if surpluslist[i] >= 0 : 
                surplusTot = surplusTot + surpluslist[i]
        return precTot,evapoTot,deficitTot,surplusTot

    def finalResult(self,surpluslist):
        for index in range(0,12) :
            if surpluslist[index] < 0 :
                self.__finalResultlist.insert(index,"InSufficient")
            elif surpluslist[index] > 0 :
                self.__finalResultlist.insert(index,"extra")
            else :
                self.__finalResultlist.insert(index,"Sufficient")
        return self.__finalResultlist