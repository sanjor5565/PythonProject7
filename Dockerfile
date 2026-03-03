FROM python:3.12

ENV PYTHONUBUFFEREPD=1

WORKDIR /app

COPY req.txt .

RUN pip install --upqrade pip &&  \
    pip install -r req.txt


COPY nginx/nginx.conf /etc/nginx/comf.d/

COPY . /app/

#CMD f"uvicorn", "hotel_app.main:booking_app","--host", "0.0.0.0", "--port"."8000"