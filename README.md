<h1 align="center"><img src=".github/assets/title.jpg" alt="Rust Legacy for Archipelago" width="830"></h1>

<p align="center">
  <a href="../../releases/latest/download/rustlegacy.apworld"><img src=".github/assets/button-apworld.png" alt="Download the apworld" height="60"></a>
  <a href="https://rustlegacy.io/archipelago"><img src=".github/assets/button-yaml.png" alt="Build your YAML" height="60"></a>
  <a href="https://sbox.game/redfive/rustlegacy"><img src=".github/assets/button-play.png" alt="Play Rust Legacy" height="60"></a>
</p>

[Rust Legacy](https://rustlegacy.io), the 2013 survival game on [s&box](https://sbox.game), as one game of an
[Archipelago](https://archipelago.gg) multiworld. Play it alone or with friends in the same lobby: **one world is one slot**.

You wake up on the island with 25 recipes, from the bow to the wooden base. The 61 others are hidden in the other games.
Gather, hunt and fight to earn dollars, and spend them in a shop of four paths: each check you buy sends an item to
someone. Find the recipes of the Explosive Charge: a beam lights the sky over the vault. Blow it open.

> [!NOTE]
> Nothing to install in the game: the Archipelago plugin comes with it. Only the host is connected to the room. Their friends
> join the lobby as usual.

## What you need

| | Who |
| --- | --- |
| [s&box](https://sbox.game) with Rust Legacy 3.0.0 or later | Everyone who plays on the island |
| [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases/latest) 0.6.7 or later | Who generates the multiworld |
| [`rustlegacy.apworld`](../../releases/latest) from this page | Who generates the multiworld |

## 1. Make the multiworld

1. Double-click `rustlegacy.apworld`. Archipelago installs it.
2. Make your YAML file on **[rustlegacy.io/archipelago](https://rustlegacy.io/archipelago)**: name your island, set the shop and
   the vault, pick the recipes you want from the start, download. By hand, change the name in
   [Rust Legacy.yaml](Rust%20Legacy.yaml); the **Options Creator** of the Archipelago Launcher works too.
3. Put the YAML files of all the players in the `Players` folder of Archipelago, and click **Generate** in the Launcher.
4. Upload the zip of the `output` folder on [archipelago.gg/uploads](https://archipelago.gg/uploads), then **Create New Room**.
   The page of the room shows its address, such as `archipelago.gg:12345`.

> [!TIP]
> Set the number of survivors to the people really on the island: prices and amounts follow it. With the default options, count
> on an evening of 3 to 5 hours.

## 2. Play

1. In the main menu of Rust Legacy, pick **host game** and an empty save.
2. In the game settings, keep the Legacy+ preset and turn **Archipelago** on in the **Plugins** tab. Start.
3. A window asks for the room. Type its address and your name from the YAML file, or write them in the chat:

   ```
   /ap archipelago.gg:12345 Island
   ```

4. Invite your friends. They can come late: they learn every recipe the world already has.

> [!IMPORTANT]
> The world remembers its room. Next time, open the room's page on archipelago.gg to wake it, then start the save. If the room
> goes down, keep playing. What you buy is sent when it comes back.

## The shop: `/ap`

<p align="center"><img src=".github/assets/shop.jpg" alt="The shop of the four paths, in game" width="830"></p>

Four paths, bought in order. A check asks for dollars and for something done, such as 300 wood, 2 zombies, 9 walls or 3
crates. The dollars and the progress belong to everyone on the island.

| Quarter of the paths | Needs |
| --- | --- |
| First | Nothing |
| Second | Furnace and Hatchet |
| Third | Workbench and Low Quality Metal |
| Last | Gunpowder, and a gun with its ammo |

- **Dollars** come from gathering, animals, zombies, survivors, and a payday every 10 minutes.
- **Recipes** that arrive are learned by everyone at once. Blueprints and research teach nothing.
- **Packs** of resources wait in the **Deliveries** tab until someone takes them.
- **Weapons, tools and armor** you have not received yet are taken out of the loot. Each one pays a few dollars instead.

## <img src=".github/assets/logo.png" alt="" height="28"> The vault

<p align="center"><img src=".github/assets/vault.jpg" alt="The multiworld vault at dusk, its orbs lit and its beam in the sky" width="830"></p>

Your goal stands in the open, and the Archipelago logo marks it on your map (G). It stays sealed until the multiworld has sent you
the six recipes of the Explosive Charge: Workbench, Furnace, Gunpowder, Flare, Explosives and the charge itself. Then the chat says
so, its orbs light up and a beam rises over it.

It takes 20 Explosive Charges by default, 1 to 50 in your YAML. One charge is about 700 sulfur, so start a stock early. Place them on
the vault and step back: its six orbs go dark as they blow. Nobody can build within 15 m, so nobody walls it in, but nobody guards it
either.

## In the chat

What happens in the room shows in the chat of the game, with the name of who did it:

```
[Archipelago] RedFive sent Dice Fragment to Friend (Exploration 1)
[Archipelago] Friend sent Hatchet to Island (6 score)
```

| Command | Does |
| --- | --- |
| `/ap` | The window: Shop, Deliveries, Log, Connection |
| `/ap hint Furnace` | Asks the room where the Furnace is |
| `/ap hello` | Says hello in the room, under your name |
| `/ap hud` | Shows or hides the pot on your screen |
| `/ap !missing` | A command of the room, for the host and the admins |
| `/ap archipelago.gg:12345 Island` | Connects the world to a room, for the host and the admins |
| `/ap disconnect` | Back to the usual game, for the host and the admins. The seed is kept |

## Universal Tracker

[Universal Tracker](https://github.com/FarisTheAncient/Archipelago/releases) works without your YAML file. Install
`tracker.apworld` next to `rustlegacy.apworld`, start **Universal Tracker** from the Launcher, and connect it to the same
address with the same name. It lists the checks you can buy now, and follows the game live.

## When something is wrong

- **The room does not answer.** A room on archipelago.gg falls asleep after a while without a check: open its page to wake it.
  If the page shows another port, type `/ap archipelago.gg:<new port> <slot>`. Nothing is lost.
- **The address is refused on your own computer.** s&box only reaches a server on this computer on the ports 80, 443, 8080 and
  8443. Set `port: 8080` under `server_options` in the `host.yaml` of Archipelago, then connect to `localhost:8080`. A room on
  archipelago.gg has no such limit.
- **"This world already plays another seed."** One world plays one seed. Pick another save, or erase this one.
- **"Start a new world for this seed."** Same answer, or **Use this world anyway** in the window: what is built
  or stored stays, the recipes learned are lost.
- **The room has a password.** Type it in the window, not in the chat.
- **You wiped the island.** The window offers to go on with the same seed in the new world.
- **Vanilla preset.** It has no zombies and hardly any airdrop, so the plugin refuses it. Pick Legacy+.

On a dedicated server it works the same, with the [plugin](https://rustlegacy.io/plugins) and an admin who connects.

Questions and bugs: the [Issues](../../issues) of this page, or the [Discord](https://discord.gg/4ASt3cURrD) of Rust Legacy.

## Credits

The Archipelago logo is by Krista Corkos and Christopher Wilson,
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Rust Legacy is a fan-made project, affiliated with neither
Archipelago nor Facepunch Studios.
