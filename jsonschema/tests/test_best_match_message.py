from unittest import TestCase

from jsonschema import exceptions
from jsonschema.validators import _LATEST_VERSION


class TestBestMatchMessage(TestCase):
    def messages_for(self, instance, schema, **kwargs):
        errors = _LATEST_VERSION(schema).iter_errors(instance)
        return exceptions.best_match_message(errors, **kwargs)

    def test_returns_default_when_valid(self):
        # No errors -> best_match is None -> we hand back the default.
        self.assertIsNone(self.messages_for(instance="ok", schema={}))

    def test_custom_default_when_valid(self):
        message = self.messages_for(
            instance="ok", schema={}, default="all good",
        )
        self.assertEqual(message, "all good")

    def test_returns_message_for_single_error(self):
        message = self.messages_for(instance=37, schema={"type": "string"})
        self.assertEqual(message, "37 is not of type 'string'")

    def test_message_matches_best_match(self):
        # Whatever best_match would pick, we return exactly its .message.
        schema = {"properties": {"foo": {"minLength": 5}}}
        instance = {"foo": "ab"}
        errors = list(_LATEST_VERSION(schema).iter_errors(instance))
        expected = exceptions.best_match(iter(errors)).message
        self.assertEqual(
            exceptions.best_match_message(iter(errors)), expected,
        )
