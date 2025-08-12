from opensearchpy import OpenSearch

host = 'https://search-calculator-demo-ndcf7j5m35lgb3clzpmpfvcopy.ap-south-1.es.amazonaws.com'  # Use the endpoint shown in AWS
auth = ('chandru', '$23Feb2004') 

client = OpenSearch(
    hosts=[host],
    http_auth=auth,
    use_ssl=True,
    verify_certs=False,
    ssl_assert_hostname=False,
    ssl_show_warn=False
)

with open('Send_logs.py') as log_file:
    for line in log_file:
        doc = {'message': line.strip()}
        response = client.index(index="app-logs", body=doc)
        print(response)
