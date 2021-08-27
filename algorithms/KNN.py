import numpy
from sklearn import neighbors, model_selection
import pandas
# from sklearn.externals import joblib
# import sklearn.external import joblib
# import joblib
# from sklearn.externals import

import joblib


class KNN:
    __n_neighbors = 0
    __weights = 'distance'

    def __init__(self):
        pass

    '''
    The number of neighbors can be given by the users.
    '''

    def neighbors_count(self, neighbors):
        self.__n_neighbors = neighbors

    '''
    The filename can be given by user. The file should be a dataset on which KNN 
    can work. The extension of file should be .csv file only.
    '''

    def loadFile(self, filename):
        dataset = pandas.read_csv(filename)
        return dataset

    '''
    In configDataset method, class_label is the name of the column where the class 
    category is present and it returns the x and y axis for the dataset
    '''

    def configDataset(self, class_label, dataset):
        x = numpy.array(dataset.drop([class_label], axis=1))
        y = numpy.array(dataset[class_label])
        return x, y

    '''
    Datasplit method takes parameters like test_size. Test size is the percentage size which 
    indicates the %age size of test data and the remaining %age is training data and 
    returns x_train,x_test,y_train,y_test 
    '''

    def datasetSplit(self, x, y, test_size):
        x_train, x_test, y_train, y_test = model_selection.train_test_split(x, y, test_size=test_size)
        return x_train, x_test, y_train, y_test

    '''
    KNNAlgo takes the partitioned data like  x_train,x_test,y_train,y_test and returns
    the accuracy and trained model for that dataset
    '''

    def kNNAlgo(self, x_train, x_test, y_train, y_test):
        model = neighbors.KNeighborsClassifier(self.__n_neighbors, self.__weights)
        model = model.fit(x_train, y_train)
        accuracy = self.__accuracyMeasures(x_test, y_test, model)
        return (accuracy * 100), model

    '''
    Accuracy measure is the private method which is only used to see the accuracy 
    of the model. The accuracy will be given in percentage and takes parameters like
    x_test,y_test which is the test data set
    '''

    def __accuracyMeasures(self, x_test, y_test, model):
        accuracy = model.score(x_test, y_test)
        return accuracy

    '''
    KNNPredictor predictes the class on given input parameters.It is recommended that 
    this method needs to be called after loading the model saved instance,Hence it also
    takes model as the parameter.
    '''

    def kNNPredictor(self, parameters, model):
        example_tuple = numpy.array(parameters)
        example_tuple = example_tuple.reshape(1, -1)
        prediction = model.predict(example_tuple)
        return prediction

    '''
    The saveModel method saves the trained model in a filename specified by the user.
    The file is saved in .sav format.  
    '''

    def saveModel(self, model_object, path):
        joblib.dump(model_object, path)

    '''
    loadModel method loads the saved trained model.
    '''

    def loadModel(self, filename):
        loaded_model = joblib.load(filename)
        return loaded_model
