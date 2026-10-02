PYTHON := python3
SRCS   := $(wildcard */*.py)

.PHONY: check list clean

check:
	@for f in $(SRCS); do $(PYTHON) -m py_compile "$$f" || exit 1; done
	@echo "Syntax check passed for all Python modules."

list:
	@echo $(SRCS)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
