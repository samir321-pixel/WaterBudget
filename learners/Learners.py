from django.conf import settings
from algorithms.KNN import KNN
import os

class KNNLearner(KNN):
    __base_dir=settings.BASE_DIR
    __root_dataset=os.path.join(__base_dir,'static\datasets')
    __root_model_pickles=os.path.join(__base_dir,'static\model_pickles')
    
    def __init__(self):
        pass
    
    def __FileDatasetPath(self,filename):
        file_path=os.path.join(self.__root_dataset,filename)
        return file_path

    def __FilePicklePath(self,filename):
        file_path=os.path.join(self.__root_model_pickles,filename)
        return file_path

    def KnnLearner(self,neighbors,dataset_filename,save_filename,test_size):
        self.neighbors_count(neighbors)
        file_path=self.__FileDatasetPath(dataset_filename)
        dataset=self.loadFile(file_path)
        x,y=self.configDataset("CLASS_LABEL", dataset)
        x_train,x_test,y_train,y_test=self.datasetSplit(x, y,test_size)
        accuracy,model=self.kNNAlgo(x_train, x_test, y_train, y_test)
        print(accuracy)
        file_save_model_path=self.__FilePicklePath(save_filename)
        self.saveModel(model,file_save_model_path)
    
    def KnnPredictor(self,parameters,filename):
        model_path=self.__FilePicklePath(filename)
        model=self.loadModel(model_path)
        prediction=self.kNNPredictor(parameters,model)
        for i in prediction:
            if i==0:
                result="Very High"
                message="The Ground Water Level is Excellent."
                color="#006400"
            elif i==1:
                result=" High"
                message="The Ground Water Level is Very Good."
                color="green"
            elif i==2:
                result="Medium"
                message="The Ground Water Level is Good."
                color="blue"
            elif i==3:
                result="Fair"
                message="The Ground Water Level is Satisfactory."
                color="yellow"
            elif i==4:
                result="Low"
                message="The Ground Water Level is Poor."
                color="red"
            elif i==5:
                result="Very Low"
                message="The Ground Water Level is Very Poor."
                color="dark red"
        return result,message,color