from numpy import mean, std
from matplotlib import pyplot as plt
from sklearn.model_selection import KFold
from tensorflow.keras.datasets import mnist
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Dense, Flatten
from tensorflow.keras.optimizers import SGD
import cv2
import numpy as np
import os


# Загрузка и предобработка данных
def load_dataset():
    (trainX, trainY), (testX, testY) = mnist.load_data()
    trainX = trainX.reshape((trainX.shape[0], 28, 28, 1))
    testX = testX.reshape((testX.shape[0], 28, 28, 1))
    trainY = to_categorical(trainY)
    testY = to_categorical(testY)
    return trainX, trainY, testX, testY

# Масштабирование пикселей
def prep_pixels(train, test):
    train = train.astype('float32') / 255.0
    test = test.astype('float32') / 255.0
    return train, test

# Определение модели
def define_model():
    model = Sequential()
    model.add(Conv2D(32, (3, 3), activation='relu', kernel_initializer='he_uniform', input_shape=(28, 28, 1)))
    model.add(MaxPooling2D((2, 2)))
    model.add(Flatten())
    model.add(Dense(100, activation='relu', kernel_initializer='he_uniform'))
    model.add(Dense(10, activation='softmax'))
    opt = SGD(learning_rate=0.01, momentum=0.9)
    model.compile(optimizer=opt, loss='categorical_crossentropy', metrics=['accuracy'])
    return model

# Загрузка и предсказание пользовательских изображений
def predict_custom_digits(model, folder='.'):
    for i in [0, 1, 2, 3, 4, 5, 9]:
        filename = os.path.join(folder, f'digit{i}.png')
        if not os.path.exists(filename):
            print(f"Файл {filename} не найден.")
            continue

        img = cv2.imread(filename, cv2.IMREAD_GRAYSCALE)
        if img is None:
            print(f"Не удалось загрузить изображение {filename}")
            continue

        # Подготовка изображения
        img = cv2.resize(img, (28, 28))           # Сжатие до 28x28
        img = cv2.bitwise_not(img)                # Инверсия цвета: цифра белая, фон чёрный
        img = img.astype('float32') / 255.0       # Нормализация
        img = img.reshape(1, 28, 28, 1)            # Добавление размерности

        # Предсказание
        prediction = model.predict(img, verbose=0)
        predicted_class = np.argmax(prediction)
        confidence = np.max(prediction)
        print(f"{filename} -> предсказано: {predicted_class} (уверенность: {confidence:.2f})")

        # Визуализация (по желанию)
        plt.imshow(img.reshape(28, 28), cmap='gray')
        plt.title(f"digit{i}.png → {predicted_class} ({confidence:.2f})")
        plt.axis('off')
        plt.show()

# Главная функция
def run():
    trainX, trainY, testX, testY = load_dataset()
    trainX, testX = prep_pixels(trainX, testX)

    # Обучаем модель
    model = define_model()
    model.fit(trainX, trainY, epochs=10, batch_size=32, verbose=1, validation_data=(testX, testY))

    _, acc = model.evaluate(testX, testY, verbose=1)
    print(f'Итоговая точность на тесте: {acc*100:.2f}%')

    # Предсказания на пользовательских цифрах
    predict_custom_digits(model)

# Точка входа
run()
