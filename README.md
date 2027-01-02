# [Archipelago](https://archipelago.gg)

Archipelago provides a generic framework for developing multiworld capability for game randomizers. In all cases,
presently, Archipelago is also the randomizer itself.

## About this repository
This is the fork of the original Archipelago repository, this work by generating workshop codes and looking at the generated log file to see what checks are done
Once a game is finished, a new up to date workshop code will be generated

This is adding a bit of setup process but also guarantee that nothing is touched on the game files with totally no risks to your account

## How to setup
> [!NOTE]
> Be sure to read this section entierly and do it step by step

- In your game options, enable
  - Press the dented wheel on the top right of your screen
  - Go in Options > Gameplay > General
  - Toggle on "Enable Workshop Inspector" and "Enable Workshop Inspector Log File"

- In Overwatch, go in Play > More > Custom Games > Create
This is from where you'll play
- Paste your game data inside Overwatch
  - Copy the game data given by the OWArchipelago client
  - Inside the game, in the main settings page, click on the orange Import Settings button (next to Share and Copy Settings)
    - If the button doesn't show, it means the game data aren't copied in your clipboard properly
- Click the Back button
- Be sure to add AIs and choose the right team
  - Things were balanced for AI in lethal difficulty but feel free to choose another one if it make the experience better for you
  - On Escort and Hybrid maps, choose Team 2 as it is the attacking one and some checks are related to attack
    - If you switch team once bots are already in the game, be sure that the teams compositions are still balanced afterward

## AI Disclosure
For this project I'm mainly using AI for code review and understanding how Archipelago code / OW workshop files work, some JSON data files (files containing list of maps, heroes, etc...) are generated from AI \
All the code is written by hand