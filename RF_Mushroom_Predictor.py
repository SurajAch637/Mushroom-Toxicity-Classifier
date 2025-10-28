#!C:/Users/suraj/Anaconda3/python.exe
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, precision_score, recall_score
import pandas as pd
import numpy as np

#read in curated data set
data = pd.read_csv("Training_Data_Curated.csv")

#tokenize categorical data

le_poisonous = LabelEncoder()
data["Poisonous_Encoded"] = le_poisonous.fit_transform(data["Poisonous"])
le_capshape = LabelEncoder()
data["cap-shape_encoded"] = le_capshape.fit_transform(data["cap-shape"])
le_capsurf = LabelEncoder()
data["cap-surface_encoded"] = le_capsurf.fit_transform(data["cap-surface"])
le_capcolor = LabelEncoder()
data["cap-color_encoded"] = le_capcolor.fit_transform(data["cap-color"])
le_odor = LabelEncoder()
data["odor_encoded"] = le_odor.fit_transform(data["odor"])
le_habitat = LabelEncoder()
data["habitat_encoded"] = le_habitat.fit_transform(data["habitat"])

#split testing and training data
features = data[['cap-shape_encoded', 'cap-surface_encoded', 'cap-color_encoded', 'odor_encoded','habitat_encoded']]
target = np.array(data['Poisonous_Encoded'])
training_features,test_features,training_target,test_target = train_test_split(features,target,random_state=1)

#train model

RFClassifier = RandomForestClassifier(random_state=1)
RFClassifier.fit(training_features, training_target)

#function that GUI can call for user prediction based off our RFClassifier model

def Prediction(capshape: str, capsurfaces: str, capcolor: str, odor: str, habitat: str):
    """
    Given the features used to train the model, should predict whether or not a given mushroom is poisonous or edible.
    """
    #first need to tokenize our data using the tokenizer instances we created above
    new_capshape = le_capshape.transform([capshape])[0]
    new_capsurface = le_capsurf.transform([capsurfaces])[0]
    new_capcolor = le_capcolor.transform([capcolor])[0]
    new_odor = le_odor.transform([odor])[0]
    new_habitat = le_habitat.transform([habitat])[0]
    user_features = pd.DataFrame(
        [[new_capshape, new_capsurface, new_capcolor, new_odor, new_habitat]],
        columns=['cap-shape_encoded', 'cap-surface_encoded', 'cap-color_encoded', 'odor_encoded', 'habitat_encoded']
    )
    #run prediction
    prediction = RFClassifier.predict(user_features)
    return le_poisonous.inverse_transform(prediction)[0]


#Check Accuracy using Testing Data
if __name__ == '__main__':

    predictions = RFClassifier.predict(test_features)
    print(confusion_matrix(test_target, predictions))
    precision = precision_score(test_target,predictions)
    recall = recall_score(test_target, predictions)
    print("Precision of model: " + str(precision) + " Recall score for model: " + str(recall))

