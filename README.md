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

[esp.c](src/esp.c) isolates the decision logic so you can test it without a board. This educational example runs on a computer and does not include hardware drivers or the original board firmware.

```sh
gcc -std=c11 -DTEST src/esp.c -o check
./check
```

The program exits silently when all assertions pass. Hardware behavior requires separate validation.

## Next iteration

Document the communications architecture, test reconnect behavior and add access control.

[View the project on my portfolio](https://avula-yogesh.dearpause16.chatgpt.site/projects/esp) · Avula Yogesh
