# Dimensions

Dimensions are the questions asked while tagging. They organize the vocabulary, not the resources.

## `dim.parallel` (MUST)

- Dimensions sit side by side. None contains another; none has sub-dimensions.
- A dimension never appears in a name ([naming.md](naming.md) `name.no-dimension`).
- One name may answer several dimensions: `windows` answers both "what is it about?" and "what
  platform does it run on?". The vocabulary lists both.
- Dimensions are open. A new one is added when names cluster around a question none of the existing
  dimensions asks ([vocabulary.md](vocabulary.md) §New dimensions).

## `dim.card` (MUST)

Each dimension has a card in the vocabulary:

| Field | Holds |
|---|---|
| `id` | Short kebab-case identifier, used only in the vocabulary (`platform`) |
| `question` | The question it asks, as the tagger would ask it ("What does it run on?") |
| `label` | The dimension's name in the owner's language |
| `applies-to` | Resource kinds it is asked for: `digital`, `physical`, or both |
| `examples` | A few names that answer it |
| `note` | Optional: how many answers are usual, when to skip it |

## `dim.checklist` (MUST)

Dimensions are used two ways:

- **Tagging checklist.** When a person or an LLM tags a resource, it walks the cards that apply to
  the resource's kind and picks existing names for each question that has an answer. A dimension
  with no answer is skipped; a resource never needs every dimension.
- **Coverage check.** For a set of resources, count how many have at least one name from each
  dimension that applies. A dimension that is almost never answered is a sign it is not useful, or
  that its names are missing.

## Starter set

Examples to start from, not a required list: neither the cards nor their example names are in a
vocabulary until the owner approves them. Each line is a card's `id` and question.

| id | Question | applies-to | Example names |
|---|---|---|---|
| `kind` | What kind of thing is it? | both | `article`, `video`, `repo`, `app`, `book`, `tool`, `device` |
| `subject` | What is it about? | both | `networking`, `cooking`, `investing` |
| `platform` | What does it run on or fit? | both | `windows`, `macos`, `android`, `ios`, `web` |
| `medium` | Is it physical or digital? | both | `physical`, `digital` |
| `source` | Who made or publishes it? | both | `github`, `youtube`, `ikea` |
| `state` | Where does it stand for me? | both | `installed`, `wishlist`, `purchased`, `to-read`, `archived` |
| `location` | Where is it kept? | physical | `living-room`, `storage-box-3`, `office` |
| `condition` | What condition is it in? | physical | `new`, `used`, `broken` |
| `quality` | What do I think of it? | both | `favorite`, `reference` |

An attribute with no card (material, colour) is either a name under an existing card or the
start of a new one; test it with [vocabulary.md](vocabulary.md) §New dimensions.

`source` and `state` names describe the owner's relation to things, so they differ most between
owners. `subject` grows the largest; its names follow [naming.md](naming.md) like any other.
