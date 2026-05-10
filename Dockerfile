# शक्तिशाली Ubuntu का आधार
FROM ubuntu:22.04

# सभी भाषाएं और टूल्स एक साथ
RUN apt-get update && apt-get install -y \
    python3 python3-pip \
    curl git build-essential g++ default-jdk \
    ttyd rclone sudo nano

# डैशबोर्ड के लिए सेटअप
WORKDIR /app
COPY . /app
RUN pip3 install flask

# पोर्ट्स (8080 डैशबोर्ड के लिए, 7681 टर्मिनल के लिए)
EXPOSE 8080 7681

# डैशबोर्ड शुरू करने की कमांड
CMD ["python3", "app.py"]
