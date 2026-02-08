FROM baseImage
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["python", "new.py"]
EXPOSE 50000
