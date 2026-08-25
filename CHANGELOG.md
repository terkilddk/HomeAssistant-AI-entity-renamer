# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2026-08-25

### Added
- Support for OpenRouter and any other OpenAI-compatible provider via a configurable API base URL
- Configurable model (e.g. `gpt-4o`, `anthropic/claude-sonnet-4.5`, `google/gemini-2.5-flash`)

### Fixed
- API key, base URL, and model changes made via the integration's Configure dialog are now actually used (previously only the initial setup data was read)

## [1.0.0] - 2025-04-22

### Added
- Initial release of AI Entity Renamer
- View all entities with their area, device, name, and entity ID
- Filter entities by area, device, or search term
- Select multiple entities for bulk renaming
- Get AI-powered name suggestions from OpenAI
- Apply suggested names individually or all at once
- Access via a dedicated sidebar icon
- Service API for programmatically renaming entities
