# atcost-auto-invoice

## Table of content: 
1. Overview
2. Technology used
3. Installation
4. Process flow
5. SAM CLI to build and test locally
6. Contributors

## Overview: 
This project is use to generate the invoice by taking input in .xls file format and give the output in .tar format.

### Input
![Sample](img/input_atcost.png)

### Output
![Sample](img/invoice.png)

## Technology used
### S3 Bucket: 
An Amazon S3 bucket is a public cloud storage resource available in Amazon Web Services' (AWS) Simple Storage Service (S3), an object storage offering. Amazon S3 buckets, which are similar to file folders, store objects, which consist of data and its descriptive metadata.

### Amazon Lambda: 
AWS Lambda is an event-driven, serverless computing platform provided by Amazon as a part of Amazon Web Services. It is a computing service that runs code in response to events and automatically manages the computing resources required by that code.

### AWS CLI:
The AWS Command Line Interface (CLI) is a unified tool to manage your AWS services. With just one tool to download and configure, you can control multiple AWS services from the command line and automate them through scripts.

### AWS SAM CLI:
The AWS Serverless Application Model (SAM) is an open-source framework for building serverless applications. It provides shorthand syntax to express functions, APIs, databases, and event source mappings. With just a few lines per resource, you can define the application you want and model it using YAML.

### Docker:
Docker is an open source containerization platform. It enables developers to package applications into containers—standardized executable components combining application source code with the operating system (OS) libraries and dependencies required to run that code in any environment.

## Installation: 
### To use the SAM CLI, you need the following tools.

* AWS CLI - [Install AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
* SAM CLI - [Install the SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-install.html)
* [Python 3 installed](https://www.python.org/downloads/)
* Docker - [Install Docker community edition](https://hub.docker.com/search/?type=edition&offering=community)

You can check whether you have installed everything by typing the following commands:
```
aws --version
sam --version
python --version
docker --version
```

## Process flow

![Sample](img/atcost_auto_invoice_chartflow.png)

- Client will upload the file in s3 bucket `atcost-supplier-invoice-data`.
- Once file uploaded to S3 bucket a trigger will invoke the lambda function.
- The invoices will be compressed into a single file and will be available for download. For now the email will be coming from `metabase.atcost@calance.in`.

![Sample](img/mail_out_atcost.png)

## Use the SAM CLI to build and test locally
Allows you to run your serverless application locally for quick development and testing. When you run this command in a directory that contains your serverless functions and your AWS SAM template, it creates a local HTTP server that hosts all of your functions.

```
cd atcost-auto-invoice
sam build
sam local invoke -e ./atcost-auto-invoice/sample/event_file.json/
```
## Contributors
- Project Manager: [Arpit Goyal](https://github.com/agoyalcalance)
- Developers: [Dasari Lakshmi](https://github.com/DLNS-calance), [Rajni Vechas](https://github.com/rvCalance), [Sumit Kumar Singh](https://github.com/sumit-singh-27)
