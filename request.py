import requests


# send a get request to the server and get the response
def send_get_request(url, headers):
    response = requests.get(url, headers=headers)
    return response


# send a post request to the server and get the response
def send_post_request(url, headers, data):
    response = requests.post(url, headers=headers, data=data)
    return response


ua = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/63.0.3239.132'


def main():
    # define a api map
    # key: api name, value: api url
    api = {
        'get': 'http://httpbin.org/get',
        'post': 'http://httpbin.org/post'
    }
    # define a header
    headers = {
        'User-Agent': ua
    }
    # define a data
    data = {
        'name': 'germey',
        'age': 22
    }
    response = send_get_request(api.get('get'), headers)
    print(response.text)

    response = send_post_request(api.get('post'), headers, data)
    print(response.text)


if __name__ == '__main__':
    main()
