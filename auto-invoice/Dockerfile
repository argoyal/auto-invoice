FROM public.ecr.aws/lambda/python:3.8

COPY requirements.txt ./

RUN pip install -r requirements.txt

COPY app.py mail.py process.py s3_utils.py ./template/index.html ./

CMD ["app.lambda_handler"]
