FROM electropi_img:latest

WORKDIR /usr/local/app

COPY . .

RUN python downlod_models.py

CMD ["streamlit", "run", "app.py"]