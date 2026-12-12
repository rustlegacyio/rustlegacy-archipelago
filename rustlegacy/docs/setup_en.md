# Rust Legacy Setup Guide

## Required software

- [s&box](https://sbox.game) and Rust Legacy, which s&box downloads by itself. Only the person hosting the world connects to
  Archipelago: the others join the lobby as usual.
- [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases/latest) 0.6.7 or later and the Rust Legacy apworld, for
  the person who generates the multiworld.

## Generating

1. Double-click `rustlegacy.apworld` to install it.
2. Make a YAML file on [rustlegacy.io/archipelago](https://rustlegacy.io/archipelago), or with **Options Creator** in the
   Archipelago Launcher.
3. Set the number of survivors (`expected_players`) to the people who will play this world together: prices and amounts follow it.
4. Put the YAML files of everyone in the `Players` folder and use **Generate**. Upload the result on
   [archipelago.gg](https://archipelago.gg/uploads) and create a room.

## Joining

1. Create a lobby with **host game**, an empty save and the Legacy+ preset. Turn **Archipelago** on in the **Plugins** tab.
2. A window asks for the room: its address (for example `archipelago.gg:12345`), the slot name from your YAML file, and the
   password if the room has one. In the chat, `/ap archipelago.gg:12345 Island` does the same.

`/ap` opens the shop. What happens in the room shows in the chat of the game. The whole guide is on
[github.com/rustlegacyio/rustlegacy-archipelago](https://github.com/rustlegacyio/rustlegacy-archipelago).

The world remembers the room: next time, open the room's page to wake it, and the plugin connects by itself. If the connection drops, keep playing. What you bought
is sent when it comes back.

## A server on your own computer

s&box only allows local connections on ports 80, 443, 8080 and 8443. Set `port: 8080` in the `server_options` of
Archipelago's `host.yaml`, then connect to `localhost:8080`.
