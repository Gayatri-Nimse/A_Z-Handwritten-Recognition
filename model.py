from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

def create_model():
    model = Sequential()
    model.add(Dense(16, activation='relu', input_shape=(784,)))
    model.add(Dense(16, activation='relu'))
    model.add(Dense(26, activation='softmax')) 
    model.compile(loss='categorical_crossentropy', metrics=['accuracy'])
    return model
