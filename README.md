# OpenDevKit

A small, dependency-free Python toolkit for everyday developer tasks. Python 3.10+.

## Quick start

Download or clone this repository, open a terminal in its directory and run:

```sh
python opendevkit.py --help
python opendevkit.py json example.json
python opendevkit.py password --length 32
python opendevkit.py sha256 example.json
python opendevkit.py encode "Hello"
python opendevkit.py decode SGVsbG8=
python -m unittest -v
```

JSON formatting prints to stdout without overwriting files. Base64 is not encryption. Passwords are generated locally using Python's secrets module; avoid sharing generated passwords or passing sensitive text in shell arguments. SHA-256 alone is not suitable for storing passwords.

## Türkçe

OpenDevKit, geliştiricilerin günlük işlemlerini kolaylaştırmayı hedefleyen, ek bağımlılık gerektirmeyen bir Python komut satırı aracıdır. JSON doğrulama ve biçimlendirme, rastgele parola üretme, SHA-256 hesaplama ve Base64 dönüştürme özellikleri sunar. Python 3.10 veya üzeri yeterlidir. Yukarıdaki komutlarla çalıştırabilirsiniz. İşlemler yerel olarak yapılır. Base64 şifreleme değildir. Hassas verileri komut satırı argümanı olarak girmeyin.

## Contributing / Katkı

Issues and pull requests are welcome. Include a reproducible example for bug reports and tests for new features. Run `python -m unittest -v` before submitting changes.

## Status / Durum

Initial prototype. Adoption, downloads and downstream dependencies have not yet been measured. No compatibility or security audit is claimed.

## License

Select an open-source license (MIT recommended) before public release.
