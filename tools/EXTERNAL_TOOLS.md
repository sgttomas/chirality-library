---
name: library-tool-dependencies
description: Identify prerequisites for active Library commands and recover earlier integrations.
metadata:
  kind: instruction
  surface: tool
---
# Tool dependencies

Reading the Library requires no installation. Choose dependencies for
the operation you need. Run the following commands from the Library
root in a Python 3.12 or newer virtual environment.

| Operation | Prerequisites |
| --- | --- |
| Current preparation and declaration checks | Install PyYAML with `python3 -m pip install .`. The shell helpers require zsh. |
| [Queries](deliverables/README.md) | Also use Git with a resolvable HEAD. The pull request form of `touches` needs access to its host. Without Git, inspect the source declarations directly. |
| [Method selection](workflow_runtime/README.md) | Python 3 and the declared source root. Install PyYAML for structured briefs and index generation. |
| [Data application checks](../workflows/data-app-spec/WORKFLOW.md) | `python3 -m pip install ".[data-app]"` provides the YAML and JSON Schema readers. |
| [Source archive](release/README.md) | Git and Python 3. The archive builder uses only the standard library. |
| Tests and development | `python3 -m pip install ".[all]"` and `python3 -m pip install -r docs/alignment-manual/requirements.txt` for the renderer and its tests. |

Installation resolves dependencies. The commands run from the selected
source tree. A missing dependency leaves that operation unverified.
Use the [registry](REGISTRY.md) to find the affected command and its limits.

For earlier PDF, drawing, extraction, retrieval and DOMAIN integrations,
consult the [3.11.0 guide](https://github.com/sgttomas/chirality-library/blob/library-v3.11.0/tools/EXTERNAL_TOOLS.md)
with the corresponding edition. Those instructions describe historical
work and are outside the current installation.
