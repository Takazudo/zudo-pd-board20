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

The documentation origin is `https://zudo-pd-board20.zudolab.dev`.

## Local documentation checks

Use Node 26.15.1 and pnpm 11.5.2.

```sh
pnpm install --frozen-lockfile --strict-peer-dependencies
pnpm check
pnpm build
pnpm check:links
node --test scripts/deployment.test.mjs
export GITHUB_SHA="$(git rev-parse HEAD)"
echo "$GITHUB_SHA" > doc/dist/revision.txt
pnpm exec cf deploy ./doc/dist --dry-run --no-provision
node scripts/verify-site.mjs
```

These checks cover local documentation only. Circuit validation and publication review remain separate.

## Documentation deployment

Pull requests and main pushes validate the public build without Cloudflare credentials. Main pushes archive the checked site. The production job verifies the archive checksum, compares every prebuilt asset with the archive contents, checks the current main revision and publishes to `zudo-pd-board20-docs`. Only the publish step reads `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN` from `zudo-pd-board20-docs-production`. The custom domain must already be bound. CI never provisions DNS.

The initial deployment accepts only the reviewed dashboard template at its original deployment and version IDs with 100% traffic. Later deployments require the latest version to be a single CLI rollout marked with an ancestor revision. Never override a conflict or traffic split. After publication, CI checks the homepage, project page, assets, missing-page response and `/revision.txt` against the checked files. For rollback, coordinate restoration of the previous verified Worker version with the operator and reconcile remote state before resuming.

## Template provenance

The documentation host adapts the [default template](https://github.com/Takazudo/zudo-circuit-doc/tree/1a1fa15921cb7e6af1da392a58ef82775b356af1/packages/create-zudo-circuit-doc/templates/default). Its MIT notice is preserved in [LICENSE.template](LICENSE.template). This notice covers the template materials only.

## 20 V interface

[The r3 contract](contracts/interface.json) records the pin order from the pinned source. JOUT1 pin 3 exposes ATT. The mating J5 pin 3 on the 20 V conversion board is unused. P1 belongs to that conversion board. The input module uses J2 for programming.

Run `python3 -B -m unittest discover -s tests` from the repository root. The checks read the Python specification as data and compare logical pins, including explicit NCs. Board hashes, physical pad counts and peer pins are frozen reference values. These tests cannot remeasure the omitted boards or establish hardware readiness.
