# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-07-05

### Added
- Initial release of AI Policy Generator
- AI-powered document generation using OpenAI API
- 6 document types support (Privacy Policy, Terms of Service, Return Policy, Cookie Policy, Disclaimer, Service Agreement)
- Multi-language support (English, Spanish, French, German, Portuguese)
- PDF and DOCX export functionality
- SQLite database with SQLAlchemy ORM
- FastAPI backend with comprehensive REST API
- Responsive HTML/CSS/JavaScript frontend
- Docker and Docker Compose support
- Automated setup scripts for Windows, Linux, and Mac
- API documentation with Swagger UI and ReDoc
- CORS middleware for cross-origin requests
- Health check endpoint
- Document management (list, view, export, delete)

### Features
- Step-by-step form workflow for document generation
- Recent documents sidebar
- Copy to clipboard functionality
- Error handling and user feedback
- Environment-based configuration
- Comprehensive documentation and quick start guide

## [Unreleased]

### Planned
- User authentication and account management
- Document template customization
- Batch document generation
- Document history and versioning
- Team collaboration features
- Analytics dashboard
- Mobile app
- Additional document types
- Custom branding options
- Webhook integrations
- Advanced search and filtering
- Document sharing capabilities

---

## Version History

### Release Process
1. Update version in `backend/app/config.py`
2. Update this CHANGELOG
3. Create git tag: `git tag v1.0.0`
4. Push to GitHub: `git push origin main --tags`

---

**For more information, visit [README.md](README.md)**
