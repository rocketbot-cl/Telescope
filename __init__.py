import configparser
import json
import math
import os
import requests


def request(method, url, timeout=None, **kwargs):
    DEFAULT_CONNECT_TIMEOUT = 30
    DEFAULT_READ_TIMEOUT = 300
    GET_READ_TIMEOUT = 60

    if timeout is None:
        timeout = GetParams("timeout_opcional")
    if timeout in (None, ""):
        timeout = (DEFAULT_CONNECT_TIMEOUT,
                   GET_READ_TIMEOUT if method.upper() == "GET" else DEFAULT_READ_TIMEOUT)
    else:
        message = "El timeout debe ser un número finito mayor que 0 segundos."
        try:
            values = timeout if isinstance(timeout, (tuple, list)) else (timeout, timeout)
            if len(values) != 2:
                raise ValueError
            timeout = tuple(float(value) for value in values)
        except (TypeError, ValueError, OverflowError):
            raise ValueError(message)
        if not all(math.isfinite(value) and value > 0 for value in timeout):
            raise ValueError(message)

    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"Server did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as error:
        raise Exception(f"Connection error: {error}")

global token
global server_

module = GetParams('module')

if module == 'Login':
    ruta_ = GetParams("ruta_")
    user_name = GetParams("user_name_")
    password = GetParams("password_")
    server_url = GetParams("server_url_")
    result = GetParams("result")
    SetVar(result, False)
    
    if ruta_:
        config = configparser.ConfigParser()
        config.read(ruta_)
        email_ = config.get('USER', 'user')
        pass_ = config.get('USER', 'password')
        server_ = config.get('USER', 'server')
    
    else:
        email_ = user_name
        pass_ = password
        server_ = server_url
    
    if not server_.endswith('/'):
        server_ += '/'
        
    if server_.endswith('api/'):
        server_ = server_.replace('api/', '')
    
    
    try:
        data = {'email': email_, 'password': pass_}
        res = request('POST', server_ + '/api/auth/login', data=data,
                            headers={'content-type': 'application/x-www-form-urlencoded'})

        if res.status_code == 200:
            res = res.json()
            if res['success']:
                token = res['data']
                
                SetVar(result, True)
            else:
                raise Exception(res['message'])
        else:
            raise Exception(res.content)

    except Exception as e:
        PrintException()
        raise e

if module == 'UploadDocument':
    document = GetParams("document")
    template_id = GetParams("template_token")
    result = GetParams("result")

    if not document:
        raise Exception("Missing document")
    if not template_id:
        raise Exception("Missing template token")

    try:
        data = {'template_token': template_id}
        tmp = open(document, 'rb')
        res = request('POST', server_ + 'api/process/async', data=data,
                            files={'file': tmp}, headers={'Authorization': 'Bearer ' + token})

        if res.status_code == 200:
            if result:
                print(res.json())
                SetVar(result, res.json()['data'])
        else:
            raise Exception(res.json()['message'])
        try:
            tmp.close()
        except:
            pass
    except Exception as e:
        PrintException()
        raise e
    finally:
        tmp.close()

if module == 'UploadFolder':
    folder = GetParams('folder')
    template_id = GetParams('template_token')
    result = GetParams('result')

    if not folder:
        raise Exception('Missing folder')

    if not os.path.isdir(folder):
        raise Exception("The path entered is not a valid directory")

    if not template_id:
        raise Exception("Missing template token")
    try:
        files = {}
        data = {'template_token': template_id}
        for f in os.listdir(os.path.normpath(folder)):
            if os.path.basename(f).endswith('jpg') or os.path.basename(f).endswith('jpeg') or os.path.basename(f).endswith('png') or os.path.basename(f).endswith('pdf'):
                files[os.path.splitext(f)[0]] = open(os.path.join(folder, f), 'rb')
        res = request('POST', server_ + 'api/process/batch', files=files, data=data, headers={'Authorization': 'Bearer ' + token})
        if res.status_code == 200:
            if result:
                SetVar(result, res.json()['data'])
        else:
            raise Exception(res.json()['message'])
    except Exception as e:
        PrintException()
        raise e

if module == 'CheckResultStatus':
    token_ = GetParams('token_')
    result = GetParams('result')

    if not token_:
        raise Exception('Missing token')

    try:
        res = request('POST', server_ + 'api/result/check/' + token_, headers={'Authorization': 'Bearer ' + token})
        if res.status_code == 200:
            if result:
                SetVar(result, res.json()['data'])
        else:
            raise Exception(res.text)
    except Exception as e:
        PrintException()
        raise e

if module == 'GetResult':
    token_ = GetParams('token_')
    result_ = GetParams('result_')

    if not token_:
        raise Exception('Missing token')

    try:
        res = request('POST', server_ + 'api/result/get/' + token_, headers={'Authorization': 'Bearer ' + token})
        if res.status_code == 200:
            tmp = res.json()['data']
            tmp = json.loads(tmp['result'])
            if result_:
                SetVar(result_, tmp)
        else:
            raise Exception(res.text)
    except Exception as e:
        PrintException()
        raise e