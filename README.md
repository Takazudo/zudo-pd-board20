# USB-PD Board 20 V

The design specifies a 20 V USB-PD input. The historical source records the programming intent. No controller programming image is supplied.

The repository contains nine design files.

- One KiCad project settings file, `boards/zudo-pd-board20/zudo-pd-board20.kicad_pro`.
- Two KiCad library tables, `sym-lib-table` and `fp-lib-table`, beside the project settings file. Both use paths relative to the project directory.
- Four Python files in `scripts/schgen/` covering the board specification, schematic generator and two helpers.
- Two pogo-pad footprints with four and eight pads respectively.

The settings file references a schematic that is absent from this checkout. The symbol table points to `symbols/zudo-pd.kicad_sym`. This required library is missing, so the generator cannot rebuild the schematic here. The footprint table points to `footprints/kicad/zudo-power.pretty`, which contains only the two pogo-pad footprints. The PCB layout and production package are absent.

Static checks confirmed that only the project and sheet filenames and display names changed in the settings file. The sheet UUID stayed the same. These checks do not establish that the board can be assembled or manufactured. Hardware verification and release remain pending.

[Historical source revision](https://github.com/Takazudo/zudo-pd/tree/f700caa21759c2ef99a6296e100664f996eb4b43) · [Repository](https://github.com/Takazudo/zudo-pd-board20)

The reserved documentation origin is `https://zudo-pd-board20.zudolab.dev`. This tree has no deployment workflow.

## Local documentation checks

Use Node 26.15.1 and pnpm 11.5.2.

```sh
pnpm install --frozen-lockfile --strict-peer-dependencies
pnpm check
pnpm build
pnpm check:links
```

These checks cover local documentation only. Circuit validation and publication review remain separate.

## Template provenance

The documentation host adapts the [default template](https://github.com/Takazudo/zudo-circuit-doc/tree/1a1fa15921cb7e6af1da392a58ef82775b356af1/packages/create-zudo-circuit-doc/templates/default). Its MIT notice is preserved in [LICENSE.template](LICENSE.template). This notice covers the template materials only.
