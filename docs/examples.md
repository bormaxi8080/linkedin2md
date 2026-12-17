# Examples and migration

[View the generated index](../examples/output/profiles.md) or [inspect the inputs](../examples/input). To test exports without contact fields, run from the checkout.

```bash
./linkedin2md convert --input examples/input --no-contacts --output workspace/reduced
./linkedin2md convert --input examples/input --redact --output workspace/counts
```

## Existing installations

Back up your vault before updating. Keep the old files outside the checkout. Start with an empty destination and convert the authorized source files again. Copy your own notes and artifacts after comparing the old and new profiles. The old summary format may contain manually maintained fields. Never overwrite your only copy.

The positional wrappers remain available.

```bash
bash update.sh examples/input workspace/migrated workspace/migration-backup 0
bash build.sh workspace/migrated
```

Use 1 instead of 0 to regenerate summary cards. The wrappers preserve inputs. PDF generation is now opt-in through the CLI. Node.js, HackMyResume and jq are no longer required. Current rendering differs from the historical templates.
