FROM python:3.14
ENV PYTHONUNBUFFERED=1

RUN mkdir /tcgtool
WORKDIR /tcgtool

COPY . /tcgtool/
RUN pip install -r requirements.txt

CMD [ "python3"]

