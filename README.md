# Lock the Character, Lock the Look

A program that prints one reusable AI-video formula (992 characters,
inside the 1,000-character cap) for keeping an animated character
recognizable in every shot: an anchor reference sheet with frozen
identity traits, a slot-based shot prompt with a fixed negative
prompt, continuity rules (seed, reference weight, LoRA/adapter,
wardrobe/props/background, cut and eyeline discipline), a single
voice profile with dialogue-first lip-sync timing, QC/export
defaults, and a four-line troubleshooting fix list. The example
hero is Milo; swap in any character's anchor traits and the rest
of the formula stays unchanged.

## Run

```sh
python3 main.py
```

Prints the formula to stdout and exits 0. Standard library only,
no input, no files read, deterministic from any working directory.
Guards assert the character cap and that all six sections survive.

## License

MIT — see [LICENSE](LICENSE).
