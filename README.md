# DD Protobowl

ProtoBowl adapted for Disease Detectives. The ProtoBowl room UI, multiplayer socket server, keyboard controls, settings, chat, leaderboard, player statistics, question history, solo/offline mode, and answer checker are retained. The original question prompts and answer key from the DD Trainer bank are used, and every answer is entered as free text.

## Questions and categories

The source bank is read from the adjacent `Questionably-Ethical-Astronomy-Tool/dd_trainer/data/questions.json` file. Regenerate the ProtoBowl data files after changing that bank:

```sh
python3 tools/build_dd_bank.py
```

This creates `data/dd-questions.jsonl` for the server and `client/static/dd-questions.js` for the browser's offline question cache. Topics appear as category groups, with generated subcategory choices beneath them. Selecting a topic parent includes all its subcategories.

## Run locally

The upstream project uses legacy CoffeeScript 1.x dependencies and was written around its original server deployment. Run it with a compatible Node version, install dependencies from the root and `tools` package, then start the ProtoBowl server on port 5566. For client builds, use `protobowl.json` with the `debug` target; the browser will connect to `localhost:5566` and falls back to the full DD bank for solo play if the server is unavailable.

## Hosting

Firebase Hosting serves the ProtoBowl client and DD question bank; the original Node/Socket.IO room server runs as a free Render web service. The checked-in `render.yaml` defines the server. The client currently connects to `https://dd-protobowl-server.onrender.com/`; keep the Render service name aligned with that URL, or update `release.sockets` in `protobowl.json` and rebuild.

Render's free service can sleep after 15 minutes without inbound traffic. It wakes on a new HTTP request or WebSocket connection, so the first visit after a long idle period may take a short while. A live game with WebSocket activity keeps the service awake. Firebase Hosting remains the public site URL.

To enable the private room-manager login, set `DD_ROOM_ADMIN_KEY` as a secret environment variable on the Render service. In a live room, choose **Become room manager** in Settings and enter that key. The key is checked by the server and must not be committed to the repository.

Build the client with `node web.js`, then publish the generated `build/release` directory to Firebase Hosting. The Socket.IO service must be deployed separately from `render.yaml`.

## Attribution

This project is adapted from [neotenic/protobowl](https://github.com/neotenic/protobowl), with permission from its author. The repository's original license notice is retained. DD questions come from the existing DD Trainer project.
