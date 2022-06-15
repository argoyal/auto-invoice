import json
import tarfile
import numpy as np
import pandas as pd
from jinja2 import Template
from s3_utils import upload_s3_file_and_generate_url


tmpl = Template(open("index.html", "r").read())


def process_dataframe_to_json(df, key):
    """
    processes dataframe to output Json needed in the template
    """

    init_invoice_no = int(key.split('_')[-1].split('.')[0])

    df['Address'] = (df['Address']).fillna(value='')
    df['Phone No'] = df['Phone No'].fillna(value='').\
        astype(str).replace('\.0', '', regex=True)
    df['Date'] = (df['Date']).dt.strftime('%m-%d-%Y').astype(str)

    df.rename(
        columns={
            'Date': 'invoice_date',
            'Vendor': 'vendor',
            'Name': 'product_name',
            'QTY': 'product_qty',
            'AMOUNT': 'product_rate',
            'TOTAL': 'product_total',
            'Phone No': 'contact',
            'Address': 'address',
            'Item Number': 'hsn_code'
        }, inplace=True
    )

    requested_variables = df[[
        'invoice_date', 'product_name', 'product_qty', 'product_rate',
        'product_total', 'vendor', 'address', 'contact', 'hsn_code'
    ]]

    group_by = requested_variables.groupby(
        by=['invoice_date', 'vendor', 'address', 'contact'], sort=False)

    output = group_by.apply(
        lambda x: x[[
            'product_name', 'product_qty',
            'product_rate', 'product_total',
            'hsn_code'
        ]].to_json(orient="records")).rename(index='items')

    date_reset = pd.DataFrame(output).reset_index()

    rows = []
    for i in range(0, len(date_reset)):
        rows.append(init_invoice_no + i)
    
    invoice_number_df = pd.DataFrame(
        rows, columns=["invoice_number"]
    )

    concate_df = pd.concat([
        date_reset, invoice_number_df['invoice_number']], 
        axis=1
    )
    concate_df['invoice_number'] = concate_df['invoice_date'] + "-" +\
        concate_df['invoice_number'].astype(str)

    final_list_of_dict = concate_df.to_dict('index')
    final_list_of_dict_1 = list(final_list_of_dict.values())

    for lst_item in final_list_of_dict_1:
        sno = 1
        invoice_total = 0

        lst_item['items'] = [
            json.loads(string_dict) for string_dict in
            lst_item['items'][1:-1].replace('},{', '}|{').split('|')
        ]
        
        for item in lst_item['items']:
            item['sno'] = sno
            sno = sno + 1
            invoice_total = invoice_total + item['product_total']

        lst_item['invoice_total'] = invoice_total

    req_dataframe = pd.DataFrame(final_list_of_dict_1)

    req_dataframe = req_dataframe[[
        'vendor', 'address', 'contact', 'invoice_number',
        'invoice_date', 'invoice_total', 'items'
    ]]

    return json.loads(req_dataframe.to_json(orient="records", indent=2))


def generate_html_invoice(data):
    """
    generates the html invoice basis the vendor data supplied
    """

    html_out = tmpl.render(data)
    tmpl_name = "/tmp/{}.html".format(data["invoice_number"])

    with open(tmpl_name, "w") as f:
        f.write(html_out)

    return tmpl_name


def get_download_url_after_s3_upload(
    bucket_name,
    data_file,
    html_files
):
    """
    takes in the list of all HTML files prepared
    compresses it and uploads to S3. After uploading it will
    generate a download URL that will be valid for days specified
    as environment variables
    """

    filename = '/tmp/{}.tar.gz'.format(data_file.split('.')[0])
    out = tarfile.open(filename, mode='w')

    for _file in html_files:
        try:
            out.add(_file)
        except Exception as e:
            print(repr(e))
            continue

    out.close()

    key = "downloads/{}".format(filename)

    return upload_s3_file_and_generate_url(
        bucket_name, key, filename
    )
