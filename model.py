from tf_keras.models import load_model 
from PIL import Image, ImageOps
import numpy as np

def get_class(model_path, labels_path, image_path):
    # 1. Carregar o modelo e os nomes das classes
    model = load_model(model_path, compile=False)
    with open(labels_path, "r", encoding="utf-8") as arquivo:
        class_names = arquivo.read().splitlines()

    # 2. Preparar a imagem: RGB, 224x224, valores entre -1 e 1
    image = Image.open(image_path).convert("RGB")
    image = ImageOps.fit(image, (224, 224), Image.Resampling.LANCZOS)
    array = np.asarray(image, dtype=np.float32) / 127.5 - 1
    data = np.expand_dims(array, axis=0)

    # 3. Fazer a inferência
    prediction = model.predict(data)
    index = np.argmax(prediction)

    # 4. Montar a resposta
    nome = class_names[index].split(" ", 1)[1]
    confianca = prediction[0][index]
    return f"{nome} com ({confianca:.0%} de certeza)"
