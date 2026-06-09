# Contributing Guidelines

This project welcomes contributions, feedback, and improvements!

## Project Organization

### Notebooks (`notebooks/`)
- Use numbered prefixes: `01-`, `02-`, etc.
- Clear, descriptive names describing the analysis
- Include markdown explanations of each section

### Python Modules (`src/`)
- Keep functions focused and well-documented
- Add docstrings with Args and Returns
- Use type hints where applicable

### Data (`data/`)
- `raw/`: Original datasets from Kaggle (do not modify)
- `processed/`: Cleaned, merged datasets ready for analysis/viz

### Dashboards (`dashboards/`)
- Power BI files with clear naming
- Document any SQL queries or data connections

## Workflow

1. Create a new branch for your changes
2. Update notebooks or scripts
3. Ensure all dependencies are listed in `requirements.txt`
4. Test locally before pushing
5. Commit with clear messages
6. Create a pull request with description of changes

## Code Style

- Use Python 3.8+ syntax
- Follow PEP 8 naming conventions
- Add comments for complex logic
- Use meaningful variable names

## Reporting Issues

- Be specific about the problem
- Include relevant error messages
- Suggest potential solutions if possible
