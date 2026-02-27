import unittest
from authlete.dto.grant_management_response import GrantManagementResponse

class TestGrantManagementResponse(unittest.TestCase):

    def test_deserialize_no_content_action(self):
        """
        Ensure that GrantManagementResponse can deserialize "NO_CONTENT"
        without raising keyError.
        """
        payload = '{"action": "NO_CONTENT"}'
        res = GrantManagementResponse.from_json(payload)
        self.assertEqual(res.action.name, 'NO_CONTENT')

    def test_deserialize_no_found_action(self):
        """
        Ensure that GrantManagementResponse can deserialize "NOT_FOUND"
        without raising keyError.
        """
        payload = '{"action": "NOT_FOUND"}'
        res = GrantManagementResponse.from_json(payload)
        self.assertEqual(res.action.name, 'NOT_FOUND')

if __name__ == '__main__':
    unittest.main()