# orbit-tui

Orbit's terminal frontend: a Textual app over Orbit's protocol, split out of the Orbit repository.

## Install

Orbit is expected in the checkout beside this one (`../orbit`):

```sh
uv sync
uv run orbit-tui chat
```

`orbit-tui chat` takes the options `orbit chat` took: it joins a running `orbit serve`
(`--connect`, `--remote NAME`), or runs the backend in-process with `--local`.

## Checks

```sh
uv run ruff check && uv run ruff format --check
uv run mypy
uv run pytest --cov --cov-fail-under=100
```

`docs/tui/` describes how the app works.

## License

orbit-tui is source-available under the [PolyForm Noncommercial License 1.0.0](LICENSE.md): you may
use, change and share it for any noncommercial purpose the license permits, passing on the license
and the line in [NOTICE](NOTICE). Commercial use needs a separate license from the owner,
[Daniel R Koris](https://github.com/m241dan).
