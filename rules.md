# Project Rules & Guidelines

## Development Standards

### Code Quality
- All Python code must follow PEP 8 standards
- Use type hints throughout the codebase
- Every function must have comprehensive docstrings
- Use Pydantic for data validation and settings management
- Implement proper error handling with custom exceptions
- Use decorators for cross-cutting concerns (logging, timing, etc.)

### Architecture Principles
- Follow SOLID principles
- Use dependency injection for testability
- Implement idempotent operations
- Design for parallel processing and concurrency
- Use async/await patterns where appropriate
- Implement proper separation of concerns

### Security Requirements
- Never hardcode credentials - use environment variables or secure vaults
- Implement proper SSH key management for SFTP connections
- Validate all file paths to prevent directory traversal
- Use encryption for sensitive data transmission
- Implement proper access controls

### Performance Requirements
- Optimize for network bandwidth efficiency
- Implement parallel file transfers
- Use compression where beneficial
- Monitor memory usage and implement streaming for large files
- Cache frequently accessed metadata

### Documentation Standards
- Every file must have a header with description, parameters, and summary
- Use markdown for all documentation
- Keep journal.md as append-only log
- Include examples in docstrings
- Document all configuration options

### Testing Requirements
- Write unit tests for all core functionality
- Use property-based testing for complex algorithms
- Mock external dependencies (SFTP, file system)
- Test error conditions and edge cases
- Maintain >90% code coverage

### Monitoring & Observability
- Emit structured metrics for all operations
- Use structured logging with correlation IDs
- Implement health checks
- Track performance metrics (transfer rates, error rates)
- Create dashboards for operational visibility

## Git Workflow
- Use conventional commit messages
- All PRs must pass CI/CD checks
- Require code review for all changes
- Use feature branches for development
- Tag releases with semantic versioning

## Configuration Management
- Use YAML for human-readable configuration
- Validate configuration schemas
- Support environment-specific overrides
- Implement configuration hot-reloading where possible
- Document all configuration options