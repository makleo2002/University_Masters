FROM nvidia/cuda:12.3.2-runtime-ubuntu22.04

RUN apt-get update && apt-get install -y \
    python3-pip \
    git \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip
RUN pip install tensorflow==2.19.0 numpy==1.26.4 matplotlib==3.8.2 scipy==1.11.4

WORKDIR /app
COPY . .fff

ENV TF_FORCE_GPU_ALLOW_GROWTH=true
ENV MPLBACKEND=Agg

# Запуск скрипта с логированием
CMD ["python3", "-u", "train.py"]