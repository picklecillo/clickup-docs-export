# Export Clickup docs to markdown

Live at [clickdocs.xyz](https://clickdocs.xyz).

![clickdocs.xyz walkthrough: enter a workspace ID and API token, run the export, download the zip](docs/media/clickdocs-walkthrough.gif)

([MP4 version](docs/media/clickdocs-walkthrough.mp4))

```sh
make install
uv sync
uv run export
```

# WIP

## fix
* [ ] only reading leaf pages D:

## tasks
* [x] makefile
* [ ] dir names and nested pages structure

## questions

1. doc vs page? clickup concept defs

## thoughts

* lambda + local ephimeral sqlite
* make compressed export last longer
*
