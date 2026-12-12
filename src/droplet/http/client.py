import requests
from typing import Any, Union
from uuid import UUID


class DropletClient:
    def __init__(self, base_url: str, api_key: str, timeout: float = 5):
        self.base_url = base_url
        self.api_key = api_key
        self.timeout = timeout

        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {api_key}'
        })


    def rate_limit(self, key: str, limit: int, window: int, namespace: str = '') -> None:
        response = self.session.post(
            self.base_url + '/rate_limit',
            json={
                'key': key,
                'limit': limit,
                'window': window,
                'namespace': namespace
            },
        )

        response.raise_for_status()
        return response.json()


    def get(self, key: str, namespace: str = '') -> None:
        response = self.session.get(
            self.base_url + '/get',
            params={
                'key': key,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def get_batch(self, keys: list[str], namespace: str = ''):
        response = self.session.post(
            self.base_url + '/get_batch',
            json={
                'keys': keys,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def equal_to(self, value: Union[str, int, float, bool, UUID, bytes]):
        response = self.session.post(
            self.base_url + '/equal_to',
            json={ 'value': value }
        )

        response.raise_for_status()
        return response.json()


    def get_namespace(self, namespace: str):
        response = self.session.get(
            self.base_url + f'/namespace/{namespace}',
        )

        response.raise_for_status()
        return response.json()


    def get_ttl(self, key: str, namespace: str = ''):
        response = self.session.get(
            self.base_url + '/ttl',
            params={
                'key': key,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def increment(self, key: str, amount: int = 1, namespace: str = ''):
        response = self.session.put(
            self.base_url + '/increment',
            json={
                'key': key,
                'amount': amount,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def decrement(self, key: str, amount: int = 1, namespace: str = ''):
        response = self.session.put(
            self.base_url + '/decrement',
            json={
                'key': key,
                'amount': amount,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def compare_and_set(
            self, 
            key: str, 
            expected: Any,
            new_value: Any,
            ttl: int = 0,
            namespace: str = ''
        ):
        response = self.session.put(
            self.base_url + '/compare_and_set',
            json={
                'key': key,
                'expected': expected,
                'new_value': new_value,
                'ttl': ttl,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def set(self, key: str, value: Any, ttl: int = 0, namespace: str = ''):
        response = self.session.post(
            self.base_url + '/set',
            json={
                'key': key,
                'value': value,
                'ttl': ttl,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def set_batch(self, pairs: dict[str, Any], ttl: int = 0, namespace: str = ''):
        response = self.session.post(
            self.base_url + '/set_batch',
            json={
                'pairs': pairs,
                'ttl': ttl,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def delete(self, key: str, namespace: str = ''):
        response = self.session.delete(
            self.base_url + '/delete',
            params={
                'key': key,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def delete_batch(self, keys: list[str], namespace: str = ''):
        response = self.session.post(
            self.base_url + '/delete_batch',
            json={
                'keys': keys,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def exists(self, key: str, namespace: str = ''):
        response = self.session.get(
            self.base_url + '/exists',
            params={
                'key': key,
                'namespace': namespace
            }
        )

        response.raise_for_status()
        return response.json()


    def keys(self):
        response = self.session.get(self.base_url + '/keys')
        response.raise_for_status()
        return response.json()


    def values(self):
        response = self.session.get(self.base_url + '/values')
        response.raise_for_status()
        return response.json()


    def view(self):
        response = self.session.get(self.base_url + '/view')
        response.raise_for_status()
        return response.json()


    def count(self):
        response = self.session.get(self.base_url + '/count')
        response.raise_for_status()
        return response.json()


    # def size(self):
    #     response = self.session.get(self.base_url + '/size')
    #     response.raise_for_status()
    #     return response.json()


    def clear(self):
        response = self.session.delete(self.base_url + '/clear')
        response.raise_for_status()
        return response.json()