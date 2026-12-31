# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](http://semver.org/spec/v2.0.0.html).

## [Unreleased]
### Added
- `_clean_output` function
- `_build_bearer_headers` function
- `MyText` class
### Changed
- API call functions modified
- Prompt template modified
- Instructions modified
- `README.md` updated
- OpenRouter default model changed to `openrouter/free`
- `COMMON_RULES` renamed to `GENERAL_RULES`
- `run_mytext` function moved from `functions.py` to `core.py`
- Empty text bug fixed
- Test system modified
- Validation system modified
## [1.0] - 2026-10-23
### Added
- `polish` mode
- `preserve` tone
### Changed
- Default mode changed to `polish`
- Default tone changed to `preserve`
- Timeout default value changed to 25
- `_print_mytext_info` function modified
- `_build_instruction` function modified
- Instructions modified
- `Python 3.15` added to `test.yml`
- `Python 3.7` support dropped
- `README.md` updated
- Build system modified
- OpenRouter default model changed to `nvidia/nemotron-3-super-120b-a12b:free`
## [0.9] - 2026-09-30
### Added
- `text` CLI argument
### Changed
- Providers credentials load bug fixed
- API call functions modified
- Cerebras default model changed to `gpt-oss-120b`
- Cloudflare API call bug fixed
- Test system modified
- Validation system modified
- CLI arguments modified
- `README.md` updated
- OpenRouter default model changed to `z-ai/glm-5.2:free`
- NVIDIA default model changed to `nvidia/nemotron-3-super-120b-a12b`
- `max_retries` parameter bug fixed
- `max_retries` parameter default value changed to 3
### Removed
- GitHub provider
## [0.8] - 2026-06-14
### Added
- `MyTextError` class
- `MyTextValidationError` class
- `MyTextProviderError` class
### Changed
- `grammar` mode optimized
- Instructions modified
- AI Studio default model changed to `gemma-4-31b-it`
- Cloudflare default model changed to `llama-3.1-8b-instruct-fast`
- `README.md` updated
- Test system modified
- Dependencies structure modified
## [0.7] - 2026-04-24
### Added
- `emojify` mode
- `biblical` tone
- `viking` tone
- `zen` tone
- `corporate` tone
- Tone hint
### Changed
- `README.md` updated
- Cerebras default model changed to `llama3.1-8b`
- Instructions modified
## [0.6] - 2026-03-11
### Added
- GitHub provider
### Changed
- CLI functions moved to `cli.py`
- CLI messages updated
- CLI modified
- OpenRouter default model changed to `openai/gpt-oss-20b:free`
- Test system modified
- `README.md` updated
## [0.5] - 2026-02-18
### Added
- `--provider` argument
- `--model` argument
- `_load_model_from_env` function
### Changed
- `model` parameter added to `run_mytext` function
- AI Studio default model changed to `gemma-3-1b-it`
- OpenRouter default model changed to `google/gemma-3-27b-it:free`
- Test system modified
- `README.md` updated
## [0.4] - 2025-12-25
### Added
- Groq provider
- NVIDIA provider
- `--loop` argument
### Changed
- Test system modified
- `README.md` updated
## [0.3] - 2025-12-17
### Added
- OpenRouter provider
- Cerebras provider
### Changed
- Test system modified
- `README.md` updated
- AI Studio main model changed to `gemini-2.5-flash`
- AI Studio fallback model changed to `gemma-3-1b-it`
- Providers moved to `providers.py`
## [0.2] - 2025-12-05
### Added
- Logo
- `summarize` mode
- `simplify` mode
- `bulletize` mode
- `shorten` mode
### Changed
- `README.md` updated
- Cloudflare fallback model changed to `meta/llama-3.1-8b-instruct-fast`
- Model switching modified
## [0.1] - 2025-11-26
### Added
- `run_mytext` function
- AI Studio provider
- Cloudflare provider
- `--mode` argument
- `--tone` argument

[Unreleased]: https://github.com/sepandhaghighi/mytext/compare/v1.0...dev
[1.0]: https://github.com/sepandhaghighi/mytext/compare/v0.9...v1.0
[0.9]: https://github.com/sepandhaghighi/mytext/compare/v0.8...v0.9
[0.8]: https://github.com/sepandhaghighi/mytext/compare/v0.7...v0.8
[0.7]: https://github.com/sepandhaghighi/mytext/compare/v0.6...v0.7
[0.6]: https://github.com/sepandhaghighi/mytext/compare/v0.5...v0.6
[0.5]: https://github.com/sepandhaghighi/mytext/compare/v0.4...v0.5
[0.4]: https://github.com/sepandhaghighi/mytext/compare/v0.3...v0.4
[0.3]: https://github.com/sepandhaghighi/mytext/compare/v0.2...v0.3
[0.2]: https://github.com/sepandhaghighi/mytext/compare/v0.1...v0.2
[0.1]: https://github.com/sepandhaghighi/mytext/compare/dde63ee...v0.1



