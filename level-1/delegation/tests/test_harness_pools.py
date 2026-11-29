"""Check the two native representations of the project's chosen child routes."""

import json
from pathlib import Path
import tomllib
import unittest

import yaml


REFERENCES = Path(__file__).resolve().parents[1] / "references"
MODELS = {"luna": "gpt-6-luna", "terra": "gpt-6.1-terra", "sol": "gpt-6.2-sol"}
EXPECTED = {
    "luna-high", "luna-max", "terra-high", "terra-xhigh", "terra-max", "sol-high",
}


class HarnessPoolTest(unittest.TestCase):
    def test_codex_roles(self):
        files = list((REFERENCES / "codex").glob("*.toml"))
        self.assertEqual({f.stem for f in files}, EXPECTED)
        for path in files:
            with self.subTest(role=path.stem), path.open("rb") as file:
                role = tomllib.load(file)
                family, effort = path.stem.split("-")
                self.assertEqual(role["name"], path.stem)
                self.assertEqual(role["model"], MODELS[family])
                self.assertEqual(role["model_reasoning_effort"], effort)
                self.assertTrue(role["description"].strip())
                self.assertTrue(role["developer_instructions"].strip())

    def test_hermes_routes(self):
        config = yaml.safe_load((REFERENCES / "hermes/config.yaml").read_text(encoding="utf-8"))
        delegation = config["delegation"]
        self.assertEqual(delegation["backend"], "model_map")
        self.assertEqual(delegation.keys(), {"backend", "backends"},
                         "The example must not replace profile-wide child settings.")
        pool = delegation["backends"]["model_map"]
        self.assertEqual(pool["default"], "luna-high")
        self.assertCountEqual([o["name"] for o in pool["options"]], EXPECTED)
        for route in pool["options"]:
            with self.subTest(option=route["name"]):
                family, effort = route["name"].split("-")
                self.assertEqual(route["model"], MODELS[family])
                self.assertEqual(route["reasoning_effort"], effort)
                self.assertTrue(route["description"].strip())
                self.assertEqual(route["fallback_providers"], [], "The sample opt-out is local to this option.")
                if route["name"] == "terra-max":
                    provider = config["providers"][route["provider"]]
                    self.assertEqual(provider["base_url"], "https://api.openai.com/v1")
                    self.assertEqual(provider["api_mode"], "codex_responses")
                    self.assertEqual(provider["extra_body"]["reasoning"]["effort"], effort)
                else:
                    self.assertEqual(route["provider"], "openai-codex")


    def test_hermes_responses_payload(self):
        try:
            from agent.transports.codex import ResponsesApiTransport
            import httpx
            from openai import OpenAI
        except ImportError as error:
            self.skipTest(f"Hermes transport dependencies unavailable: {error}")

        config = yaml.safe_load((REFERENCES / "hermes/config.yaml").read_text())
        options = config["delegation"]["backends"]["model_map"]["options"]

        for route in options:
            with self.subTest(option=route["name"]):
                provider = route["provider"]
                named = config["providers"].get(provider, {})
                url = named.get("base_url", "https://chatgpt.com/backend-api/codex")
                kwargs = ResponsesApiTransport().build_kwargs(
                    route["model"], [{"role": "user", "content": "Check this record."}],
                    instructions="Local transport test.", provider=provider,
                    base_url=url, is_codex_backend=(provider == "openai-codex"),
                    reasoning_config={"enabled": True, "effort": route["reasoning_effort"]},
                    request_overrides=named.get("extra_body"),
                )

                def receive(request):
                    payload = json.loads(request.content)
                    self.assertEqual(str(request.url), url + "/responses")
                    self.assertEqual(payload["model"], route["model"])
                    self.assertEqual(payload["reasoning"]["effort"], route["reasoning_effort"])
                    return httpx.Response(200, json={"id": "fixture", "object": "response"})

                with OpenAI(api_key="local-fixture", base_url=url,
                            http_client=httpx.Client(transport=httpx.MockTransport(receive))) as client:
                    client.responses.create(**kwargs)


if __name__ == "__main__":
    unittest.main()
