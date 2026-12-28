//! Additive, std-only governance smoke checks for this repository.
//!
//! This crate is intentionally small and deterministic: it checks that the
//! required governance files exist and that no Python files have been added
//! under `tools/`. It does not parse YAML, does not use the network, and does
//! not replace the existing `scripts/validate_governance.py` checker, which
//! performs deeper workflow and issue-form validation.

use std::fs;
use std::path::{Path, PathBuf};

/// Required governance files, relative to the repository root.
pub const REQUIRED_FILES: &[&str] = &[
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/dependabot.yml",
];

/// Result of checking a repository root.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Report {
    /// Human-readable failures, in deterministic order.
    pub failures: Vec<String>,
    /// Number of individual checks performed.
    pub checks: usize,
}

impl Report {
    /// Returns `true` when no failures were recorded.
    #[must_use]
    pub fn is_ok(&self) -> bool {
        self.failures.is_empty()
    }
}

/// Check `root` for required governance files and Python files under `tools/`.
///
/// Returns a [`Report`] whose failures are ordered first by
/// [`REQUIRED_FILES`] order, then by the sorted Python-file paths found
/// under `tools/`.
#[must_use]
pub fn check_repo(root: &Path) -> Report {
    let mut failures = Vec::new();
    let mut checks = 0usize;

    for relative in REQUIRED_FILES {
        checks += 1;
        if !root.join(relative).is_file() {
            failures.push(format!("missing required file: {relative}"));
        }
    }

    for path in find_python_files(root) {
        checks += 1;
        failures.push(format!(
            "Python file must not be added under tools/: {}",
            path.display()
        ));
    }

    Report { failures, checks }
}

/// Find Python files under `<root>/tools/`, recursively.
///
/// The `target` directory (Cargo build output) is skipped. Results are
/// sorted by path so output is deterministic. A missing `tools/` directory
/// yields an empty vector.
#[must_use]
pub fn find_python_files(root: &Path) -> Vec<PathBuf> {
    let mut found = Vec::new();
    let tools_dir = root.join("tools");
    if tools_dir.is_dir() {
        collect_python_files(&tools_dir, &mut found);
    }
    found.sort();
    found
}

fn collect_python_files(dir: &Path, found: &mut Vec<PathBuf>) {
    let entries = match fs::read_dir(dir) {
        Ok(entries) => entries,
        Err(_) => return,
    };
    let mut paths: Vec<PathBuf> = entries.filter_map(Result::ok).map(|e| e.path()).collect();
    paths.sort();
    for path in paths {
        if path.is_dir() {
            if path.file_name().is_some_and(|name| name == "target") {
                continue;
            }
            collect_python_files(&path, found);
        } else if path.extension().is_some_and(|ext| ext == "py") {
            found.push(path);
        }
    }
}
