"""Check the two native representations of the project's chosen child routes."""

import json
from pathlib import Path
import tomllib
import unittest

import yaml


REFERENCES = Path(__file__).resolve().parents[1] / "references"
MODELS = {
    "luna": "gpt-6-luna", "terra": "gpt-6.1-terra",
    "sol": "gpt-6.2-sol", "astra": "gpt-6.3-astra",
}
COMMON = {"luna-high", "terra-high", "terra-xhigh", "sol-medium", "astra-medium", "astra-high"}
CHANNELS = {"openai-codex": ("", COMMON), "openai-api": ("api", COMMON | {"sol-high"})}


def hermes_map(directory):
    path = REFERENCES / "hermes" / directory / "config.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))["delegation"]


class HarnessPoolTest(unittest.TestCase):
    def test_codex_roles(self):
        root = REFERENCES / "codex"
        expected = {name + ".toml" for name in COMMON} | {"api/sol-high.toml"}
        self.assertEqual({p.relative_to(root).as_posix() for p in root.rglob("*.toml")}, expected)
        for relative in expected:
            path = root / relative
            with self.subTest(role=relative), path.open("rb") as file:
                role = tomllib.load(file)
                family, effort = path.stem.split("-")
                self.assertEqual(role["name"], path.stem)
                self.assertEqual(role["model"], MODELS[family])
                self.assertEqual(role["model_reasoning_effort"], effort)
                self.assertTrue(role["description"].strip())
                self.assertTrue(role["developer_instructions"].strip())

    def test_hermes_routes(self):
        for provider, (directory, expected) in CHANNELS.items():
            delegation = hermes_map(directory)
            self.assertEqual(delegation["backend"], "model_map")
            self.assertEqual(delegation.keys(), {"backend", "backends"})
            pool = delegation["backends"]["model_map"]
            self.assertCountEqual([o["name"] for o in pool["options"]], expected)
            self.assertEqual(pool["default"], "sol-medium")
            for route in pool["options"]:
                name = route["name"]
                with self.subTest(option=name, provider=provider):
                    folder = "" if name in COMMON else "api"
                    path = REFERENCES / "codex" / folder / (name + ".toml")
                    role = tomllib.loads(path.read_text(encoding="utf-8"))
                    self.assertEqual(route["model"], role["model"])
                    self.assertEqual(route["reasoning_effort"], role["model_reasoning_effort"])
                    self.assertEqual(route["description"], role["description"])
                    self.assertEqual(route["fallback_providers"], [])
                    self.assertEqual(route["provider"], provider)

    def test_caller_ceiling_matrix(self):
        # Check the published order against both real maps, including higher effort.
        order = [line.split("`")[1] for line in (REFERENCES / "models.md").read_text(
            encoding="utf-8").splitlines() if line.partition(". ")[0].isdigit()]
        self.assertEqual(order, list(MODELS.values()))
        for provider, (directory, _) in CHANNELS.items():
            pool = hermes_map(directory)["backends"]["model_map"]
            allowed = set()
            for caller, additions in zip(order, [
                {"luna-high"}, {"terra-high", "terra-xhigh"},
                {"sol-medium", "sol-high"} if directory else {"sol-medium"},
                {"astra-medium", "astra-high"},
            ], strict=True):
                allowed.update(additions)
                with self.subTest(provider=provider, caller=caller):
                    eligible = {o["name"] for o in pool["options"]
                                if order.index(o["model"]) <= order.index(caller)}
                    self.assertEqual(eligible, allowed)
                    self.assertEqual(pool["default"] in eligible, caller in (MODELS["sol"], MODELS["astra"]))

    def test_hermes_responses_payload(self):
        try:
            from agent.transports.codex import ResponsesApiTransport
            import httpx
            from openai import OpenAI
        except ImportError as error:
            self.skipTest(f"Hermes transport dependencies unavailable: {error}")

        for directory, _ in CHANNELS.values():
            for route in hermes_map(directory)["backends"]["model_map"]["options"]:
                self.check_payload(route, ResponsesApiTransport, OpenAI, httpx)

    def check_payload(self, route, transport, client_type, httpx):
        provider = route["provider"]
        url = ("https://chatgpt.com/backend-api/codex" if provider == "openai-codex"
               else "https://api.openai.com/v1")
        with self.subTest(provider=provider, option=route["name"]):
            kwargs = transport().build_kwargs(
                route["model"], [{"role": "user", "content": "Check this record."}],
                instructions="Local transport test.", provider=provider,
                base_url=url, is_codex_backend=(provider == "openai-codex"),
                reasoning_config={"enabled": True, "effort": route["reasoning_effort"]},
            )

            def receive(request):
                payload = json.loads(request.content)
                self.assertEqual(str(request.url), url + "/responses")
                self.assertEqual(payload["model"], route["model"])
                self.assertEqual(payload["reasoning"]["effort"], route["reasoning_effort"])
                return httpx.Response(200, json={"id": "fixture", "object": "response"})

            with client_type(
                api_key="local-fixture", base_url=url,
                http_client=httpx.Client(transport=httpx.MockTransport(receive), trust_env=False),
            ) as client:
                client.responses.create(**kwargs)


if __name__ == "__main__":
    unittest.main()
