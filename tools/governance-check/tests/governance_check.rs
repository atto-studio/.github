//! Integration tests for the `governance-check` crate.

use governance_check::{check_repo, find_python_files, REQUIRED_FILES};
use std::fs;
use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicUsize, Ordering};

static COUNTER: AtomicUsize = AtomicUsize::new(0);

fn temp_root() -> PathBuf {
    let id = COUNTER.fetch_add(1, Ordering::SeqCst);
    let root = std::env::temp_dir().join(format!(
        "governance-check-test-{}-{id}",
        std::process::id()
    ));
    let _ = fs::remove_dir_all(&root);
    fs::create_dir_all(&root).expect("create temp root");
    root
}

fn write_file(root: &Path, relative: &str) {
    let path = root.join(relative);
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent).expect("create parent dirs");
    }
    fs::write(&path, "placeholder\n").expect("write fixture file");
}

fn populate_required(root: &Path) {
    for relative in REQUIRED_FILES {
        write_file(root, relative);
    }
}

#[test]
fn passes_when_all_required_files_exist() {
    let root = temp_root();
    populate_required(&root);
    let report = check_repo(&root);
    assert!(report.is_ok(), "unexpected failures: {:?}", report.failures);
    assert_eq!(report.checks, REQUIRED_FILES.len());
    let _ = fs::remove_dir_all(&root);
}

#[test]
fn fails_when_a_required_file_is_missing() {
    let root = temp_root();
    populate_required(&root);
    fs::remove_file(root.join("SECURITY.md")).expect("remove fixture");
    let report = check_repo(&root);
    assert!(!report.is_ok());
    assert_eq!(
        report.failures,
        vec!["missing required file: SECURITY.md".to_string()]
    );
    let _ = fs::remove_dir_all(&root);
}

#[test]
fn fails_on_python_file_under_tools() {
    let root = temp_root();
    populate_required(&root);
    write_file(&root, "tools/extra/check.py");
    let report = check_repo(&root);
    assert!(!report.is_ok());
    assert_eq!(report.failures.len(), 1);
    assert!(report.failures[0].contains("tools/extra/check.py"));
    let _ = fs::remove_dir_all(&root);
}

#[test]
fn ignores_python_files_outside_tools_and_target_dir() {
    let root = temp_root();
    populate_required(&root);
    write_file(&root, "scripts/validate_governance.py");
    write_file(&root, "tools/governance-check/target/generated.py");
    assert!(find_python_files(&root).is_empty());
    assert!(check_repo(&root).is_ok());
    let _ = fs::remove_dir_all(&root);
}

#[test]
fn required_files_cover_the_governance_surface() {
    for expected in [
        "CONTRIBUTING.md",
        "SECURITY.md",
        "CODE_OF_CONDUCT.md",
        ".github/PULL_REQUEST_TEMPLATE.md",
        ".github/dependabot.yml",
    ] {
        assert!(REQUIRED_FILES.contains(&expected), "missing {expected}");
    }
    assert!(
        REQUIRED_FILES
            .iter()
            .any(|f| f.starts_with(".github/ISSUE_TEMPLATE/")),
        "expected at least one issue template"
    );
}
