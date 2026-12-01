# Makefile for the DSD-8 Processor Project

PYTHON ?= python

.PHONY: all test conformance wave clean lint help

help:
	@echo "Available targets:"
	@echo "  make all          - Run discovered benches, baseline traces, sample pipelines and syntax lint"
	@echo "  make test         - Run all unit and integration testbenches"
	@echo "  make conformance  - Run 40 baseline and 2 additional programs"
	@echo "  make wave TB=tb_alu [TEST=T01 | ASM=multiply] - Generate/open a waveform"
	@echo "  make lint         - Check syntax of all RTL modules"
	@echo "  make clean        - Remove build .vvp files; preserve waveform evidence"

all:
	$(PYTHON) scripts/run_all.py

test:
	$(PYTHON) scripts/run_all.py --unit-only

conformance:
	$(PYTHON) scripts/run_all.py --conformance-only

wave:
	$(if $(TB),,$(error Usage: make wave TB=tb_alu [TEST=T01 | ASM=multiply]))
	$(PYTHON) scripts/run_wave.py $(TB) $(if $(TEST),--test $(TEST),) $(if $(ASM),--asm $(ASM),)

lint:
	$(PYTHON) scripts/run_all.py --lint-only

clean:
	$(PYTHON) -c "from pathlib import Path; [p.unlink() for p in Path('build').rglob('*.vvp') if p.is_file()]"
