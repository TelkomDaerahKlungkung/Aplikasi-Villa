import json
import toml

# Baca file JSON
with open("service-account-key.json", "r") as json_file:
    data = json.load(json_file)

# Simpan sebagai file TOML
with open("data.toml", "w") as toml_file:
    toml.dump(data, toml_file)
