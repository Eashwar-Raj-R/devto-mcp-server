import os
import requests
import logging

from dotenv import load_dotenv

load_dotenv()

def auth_header():

    api_key = os.getenv('API_KEY')

    if not api_key:
        raise ValueError("DEV.to API key is missing")
    
    headers = {
        "api-key": os.getenv('api_key'),
        "Content-Type": "application/json"
        }

    return headers

def dev(method, path, payload=None, id=None):

    url = 'https://dev.to'+path

    if method == 'get':

        response = requests.get(url=url, headers=auth_header(), timeout=30)

        try:
            return response.status_code, response.json()
        except ValueError:
            return response.status_code, {'error': response.text[:500]}
        
    elif method == 'post':
        
        response = requests.post(url=url, headers=auth_header(), json=payload, timeout=30)

        try:
            return response.status_code, response.json()
        except ValueError:
            return response.status_code, {'error': response.text[:500]}
        
    elif method == 'update':
            
            response = requests.put(url=url, headers=auth_header(), json=payload, timeout=30)
    
            try:
                return response.status_code, response.json()
            except ValueError:
                return response.status_code, {'error': response.text[:500]}
        
    return None, None

def list_my_article_dev_to():
    status, response = dev('get', '/api/articles/me/all')

    if status == 200:
            logging.info(f'Retieved the articles successfully')
            return {'message': 'Retieved the articles successfully', 'content':response}
    elif status == 401:
            logging.info(f'Unauthorized')
            return {'message' : 'Unauthorized', 'content' : response}
    else:
        return {'message' : response}

def get_article_dev_to(id):
    status, response = dev('get', f'/api/articles/{id}')

    if status == 200:
            logging.info(f'Retieved the articles successfully')
            return {'message': 'Retieved the articles successfully', 'content':response}
    elif status == 401:
            logging.info(f'Unauthorized')
            return {'message' : 'Unauthorized', 'content' : response}
    elif status == 404:
            logging.info(f'Artilce not found')
            return {'message' : 'Artilce not found', 'content' : response}
    else:
        return {'message' : response}
    
def create_article_dev_to(title, content, series, cover_image, canonical_url, description, tags, published):

    payload = {
                "article": {
                "title": title,
                "body_markdown": content,
                "published": published,
                "series": series,
                "main_image": cover_image,
                "canonical_url": canonical_url,
                "description": description,
                "tags": tags
                }
            }

    logging.info(f'Payload formed : {payload}')

    status, response = dev('post', '/api/articles', payload)

    if status == 201:
            logging.info(f'Article posted successfully')
            return {'message': 'Article posted successfully', 'content':response}
    elif status == 401:
            logging.info(f'Unauthorized')
            return {'message' : 'Unauthorized', 'content' : response}
    elif status == 422:
        logging.info(f'Unprocessable entity')
        return {'message' : 'Unprocessable entity', 'content' : response}
    else:
        return {'message' : response}

def update_article_dev_to(id, title, content, series, cover_image, canonical_url, description, tags, published):

    payload = {
                "article": {
                "title": title,
                "body_markdown": content,
                "published": published,
                "series": series,
                "main_image": cover_image,
                "canonical_url": canonical_url,
                "description": description,
                "tags": tags
                }
            }

    logging.info(f'Payload formed : {payload}')

    status, response = dev('update', f'/api/articles/{id}',payload)

    if status == 200:
            logging.info(f'Article updated successfully')
            return {'message': 'Article updated successfully', 'content':response}
    elif status == 401:
            logging.info(f'Unauthorized')
            return {'message' : 'Unauthorized', 'content' : response}
    elif status == 404:
            logging.info(f'Artilce not found')
            return {'message' : 'Artilce not found', 'content' : response}
    elif status == 422:
        logging.info(f'Unprocessable entity')
        return {'message' : 'Unprocessable entity', 'content' : response}
    else:
        return {'message' : response}
    
