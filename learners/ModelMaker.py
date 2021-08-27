from learners.Learners import KNNLearner

def GroundWaterModelMaker():
    knnlearner=KNNLearner()
    knnlearner.KnnLearner(5,"GroundWaterDataset.csv","GroundWaterModelPickle.sav",0.2)
    
if __name__=="__main__":
    GroundWaterModelMaker()