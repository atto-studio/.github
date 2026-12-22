//! Command-line entry point for `governance-check`.
//!
//! Usage: `governance-check <repo-root>`
//!
//! Exits `0` when all checks pass, `1` when any check fails, and `2` on
//! a usage error (wrong number of arguments).

use std::env;
use std::path::Path;
use std::process::ExitCode;

use governance_check::check_repo;

fn main() -> ExitCode {
    let args: Vec<String> = env::args().collect();
    if args.len() != 2 {
        eprintln!(
            "usage: {} <repo-root>",
            args.first().map_or("governance-check", String::as_str)
        );
        return ExitCode::from(2);
    }

    let report = check_repo(Path::new(&args[1]));
    if report.is_ok() {
        println!("governance-check: ok ({} checks)", report.checks);
        ExitCode::SUCCESS
    } else {
        for failure in &report.failures {
            eprintln!("governance-check: {failure}");
        }
        eprintln!(
            "governance-check: {} failure(s) in {} checks",
            report.failures.len(),
            report.checks
        );
        ExitCode::from(1)
    }
}
