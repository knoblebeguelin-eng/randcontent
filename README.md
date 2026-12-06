# randcontent

`randcontent` prints random personal names, short text snippets, and simple JSON or CSV records from the command line. Use it for fixtures, placeholders, and quick examples. Pass `--seed` when you need the same output again.

The program uses only the Python standard library. `requirements.txt` lists no third-party packages.

## Requirements

Python 3.9 or newer.

## Install

Clone the repository and run it from the repository root:

```bash
git clone https://origin.cursor.com/git/knoble-beguelin/randcontent.git
cd randcontent
python3 -m randcontent --help
```

To install the `randcontent` command:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
randcontent --help
```

## Usage

Five names:

```bash
python3 -m randcontent names --count 5 --seed 1
```

```text
Isla Duarte
Sofia Costa
Lucas Walsh
Yuki Walsh
Freya Sato
```

Two short snippets:

```bash
python3 -m randcontent text --count 2 --sentences 2 --seed 1
```

```text
The editor checked the draft and then opened an empty crate. A mechanic labeled a box of samples before lunch.

Once the rain stopped, a mechanic left a box of samples. The courier labeled a paper map on a Tuesday.
```

Two JSON records:

```bash
python3 -m randcontent data --format json --count 2 --seed 1
```

```json
[
  {
    "id": 1,
    "name": "Isla Duarte",
    "email": "isla.duarte@example.com",
    "city": "Nairobi",
    "joined": "2017-08-25",
    "active": true,
    "score": 66.7
  },
  {
    "id": 2,
    "name": "Freya Sato",
    "email": "freya.sato@example.com",
    "city": "Oslo",
    "joined": "2023-01-27",
    "active": true,
    "score": 62.2
  }
]
```

Three CSV rows:

```bash
python3 -m randcontent data --format csv --count 3 --seed 1
```

```text
id,name,email,city,joined,active,score
1,Isla Duarte,isla.duarte@example.com,Nairobi,2017-08-25,true,66.7
2,Freya Sato,freya.sato@example.com,Oslo,2023-01-27,true,62.2
3,Ava Khan,ava.khan@example.org,Nairobi,2019-10-04,false,3.1
```

Leave out `--seed` for a different result on each run. The same seed and the same options print the same text.

After `pip install -e .`, the same commands work as `randcontent` instead of `python3 -m randcontent`.

### Command options

`randcontent names`

- `-n`, `--count` — how many names to print (default `1`, maximum `10000`)
- `--style` — `full` (default), `first`, or `last`
- `--seed` — integer seed

`randcontent text`

- `-n`, `--count` — how many snippets to print (default `1`, maximum `10000`)
- `-s`, `--sentences` — sentences in each snippet (default `2`, maximum `10000`)
- `--seed` — integer seed

`randcontent data`

- `-n`, `--count` — how many records to print (default `5`, maximum `10000`)
- `-f`, `--format` — `json` (default) or `csv`
- `--compact` — print JSON on one line
- `--seed` — integer seed

Each record has `id`, `name`, `email`, `city`, `joined`, `active`, and `score`. Email addresses use the reserved `example.com`, `example.org`, and `example.net` domains. `joined` is a date from 2016 through 2026.

```bash
python3 -m randcontent names --count 3 --style first --seed 2
python3 -m randcontent data --format json --count 1 --compact --seed 4
python3 -m randcontent --version
```

## Tests

From the repository root:

```bash
python3 -m unittest discover -s tests -v
```

## License

Released under the MIT License. See [LICENSE](LICENSE).
