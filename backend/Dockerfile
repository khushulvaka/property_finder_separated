FROM python:3.13.7
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 10000
CMD ["gunicorn", "property_finder_separated.wsgi:application", "--bind", "0.0.0.0:10000"]
