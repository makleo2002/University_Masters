import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import mnist
from tensorflow.keras.utils import to_categorical
import numpy as np
from PIL import Image

# Загрузка данных
(x_train, y_train), (x_test, y_test) = mnist.load_data()
x_train = x_train.reshape(-1, 28, 28, 1).astype("float32") / 255.0
x_test = x_test.reshape(-1, 28, 28, 1).astype("float32") / 255.0
y_train = to_categorical(y_train, 10)
y_test = to_categorical(y_test, 10)

# Модель с Batch Normalization
model = models.Sequential([
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),

    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),

    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.BatchNormalization(),
    layers.Dense(10, activation='softmax')
])

# Компиляция и обучение
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

model.fit(x_train, y_train, epochs=5, batch_size=128, validation_split=0.1)
test_loss, test_acc = model.evaluate(x_test, y_test)
print("Test accuracy:", test_acc)

# Загрузка и обработка изображения
def load_image(path):
    img = Image.open(path).convert('L')        # в градации серого
    img = img.resize((28, 28))                 # изменить размер
    img = np.array(img)
    img = 255 - img                            # инверсия: белая цифра на чёрном фоне
    img = img.astype("float32") / 255.0        # нормализация
    img = img.reshape(1, 28, 28, 1)            # форма для модели
    return img

# Предсказание
image = load_image("my_digit.png")             # путь к твоему файлу
prediction = model.predict(image)
predicted_label = np.argmax(prediction)

print("Распознанная цифра:", predicted_label)