import unittest

from flask import json

from openapi_server.models.thing import Thing  # noqa: E501
from openapi_server.models.unregistered_thing import UnregisteredThing  # noqa: E501
from openapi_server.test import BaseTestCase


class TestDefaultController(BaseTestCase):
    """DefaultController integration test stubs"""

    def test_events_post(self):
        """Test case for events_post

        Trigger Event
        """
        body = None
        headers = { 
            'Content-Type': 'application/json',
        }
        response = self.client.open(
            '/events',
            method='POST',
            headers=headers,
            data=json.dumps(body),
            content_type='application/json')
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_events_stream_get(self):
        """Test case for events_stream_get

        Get Event Stream
        """
        headers = { 
        }
        response = self.client.open(
            '/events/stream',
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_things_get(self):
        """Test case for things_get

        List things
        """
        headers = { 
            'Accept': 'application/json',
        }
        response = self.client.open(
            '/things',
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_things_id_actions_name_post(self):
        """Test case for things_id_actions_name_post

        Action thing
        """
        body = None
        headers = { 
            'Content-Type': 'application/json',
        }
        response = self.client.open(
            '/things/{id}/actions/{name}'.format(id=56, name='name_example'),
            method='POST',
            headers=headers,
            data=json.dumps(body),
            content_type='application/json')
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_things_id_automation_resume_post(self):
        """Test case for things_id_automation_resume_post

        Resume Automation
        """
        headers = { 
        }
        response = self.client.open(
            '/things/{id}/automation/resume'.format(id=56),
            method='POST',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_things_id_delete(self):
        """Test case for things_id_delete

        Delete thing
        """
        headers = { 
        }
        response = self.client.open(
            '/things/{id}'.format(id=56),
            method='DELETE',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_things_id_get(self):
        """Test case for things_id_get

        Thing Details
        """
        headers = { 
            'Accept': 'application/json',
        }
        response = self.client.open(
            '/things/{id}'.format(id=56),
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_things_id_properties_get(self):
        """Test case for things_id_properties_get

        Get all properties
        """
        headers = { 
            'Accept': 'application/json',
        }
        response = self.client.open(
            '/things/{id}/properties'.format(id=56),
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_things_id_properties_name_get(self):
        """Test case for things_id_properties_name_get

        Get thing property
        """
        headers = { 
            'Accept': 'application/json',
        }
        response = self.client.open(
            '/things/{id}/properties/{name}'.format(id=56, name='name_example'),
            method='GET',
            headers=headers)
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))

    def test_things_post(self):
        """Test case for things_post

        Thing Registration
        """
        unregistered_thing = {"baseUrl":"baseUrl","name":"name","model":"model"}
        headers = { 
            'Accept': 'application/json',
            'Content-Type': 'application/json',
        }
        response = self.client.open(
            '/things',
            method='POST',
            headers=headers,
            data=json.dumps(unregistered_thing),
            content_type='application/json')
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))


if __name__ == '__main__':
    unittest.main()
