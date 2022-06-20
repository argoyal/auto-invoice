import os
from python_http_client.exceptions import HTTPError
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Content


def send_sendgrid_mail(doc_name, download_url):
    """
    sends email to the stakeholders mentioned in the list
    """

    HTML_CONTENT = """
    <p>Your invoices for data file <strong>{}</strong>
     are ready and can be download from <a href="{}">here</a>
     </p>.<br>
    <p>Please note the download link is valid for {} days</p>
    """

    to_emails = os.environ.get('EMAIL_HOSTS').split(",")
    from_email = os.environ.get('FROM_EMAIL')
    validity = os.environ.get('DOWNLOAD_LINK_VALIDITY')

    sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))

    msg = Mail(
        from_email=from_email,
        to_emails=to_emails,
        subject="Your Invoices are Ready!!",
        html_content=Content(
            "text/html",
            HTML_CONTENT.format(
                doc_name,
                download_url,
                validity
            )
        )
    )

    try:
        pass
        sg.send(msg)
    except HTTPError as e:
        print(e.to_dict)
