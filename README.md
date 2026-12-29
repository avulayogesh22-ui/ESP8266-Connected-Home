# ESP8266 Connected Home

Voice commands from the Web Speech API and app controls from Blynk reach an ESP8266 over Wi-Fi.

**Résumé project** · ESP8266 · Blynk · Wi-Fi · Web Speech API

![ESP8266 Connected Home concept](docs/concept.webp)

*Concept illustration for the engineering portfolio.*

## How it works

1. Receive control from the connected interface.
2. Translate voice or app commands to actuator actions.
3. Monitor/control the system over Wi-Fi.

The C example models relay decisions. Original device firmware and hardware photos are unavailable.

## Run the C example

[esp.c](src/esp.c) is an interactive C11 simulation by Yogesh. It runs on a computer with simulated input. Board firmware and physical validation are separate.

```sh
gcc -std=c11 -Wall -Wextra -pedantic src/esp.c -o esp
./esp
```

Example input in prompt order: `1 1 1 1 ON 10`. Expected output includes `Status: ON`.

Run `python3 tests/check.py` from the repository root to compile and check sample inputs. The [previous inline assertions](https://github.com/avulayogesh22-ui/ESP8266-Connected-Home/blob/f37a64a8ae9b8a1254e8869e0557d7a1ad7fe4a9/src/esp.c) apply to the earlier function API.

## Next iteration

Document the communications architecture, test reconnect behavior and add access control.

[View the project on my portfolio](https://avulayogesh22-ui.github.io/projects/esp/) · Avula Yogesh
