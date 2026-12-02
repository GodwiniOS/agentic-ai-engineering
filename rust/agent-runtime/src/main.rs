//! Day 01 experiment: the smallest possible agent harness, printed step by step.
//!
//! A fake "model" (a few if-statements) stands in for an LLM so the loop can be
//! seen clearly without an API key. Run: `cargo run`

#[derive(Debug)]
enum Action {
    Tool { name: &'static str, input: String },
    Answer(String),
}

/// Pretend LLM: decides the next action by looking at the history.
fn fake_model(history: &[String]) -> Action {
    let last = history.last().map(String::as_str).unwrap_or("");
    if last.starts_with("user:") {
        Action::Tool { name: "add", input: "17 25".into() }
    } else if let Some(result) = last.strip_prefix("tool[add]: ") {
        Action::Answer(format!("The total is {result}."))
    } else {
        Action::Answer("I don't know.".into())
    }
}

fn add(input: &str) -> Result<String, String> {
    let nums: Result<Vec<i64>, _> = input.split_whitespace().map(str::parse).collect();
    nums.map(|n| n.iter().sum::<i64>().to_string()).map_err(|e| e.to_string())
}

fn run(task: &str, max_steps: usize) -> Result<String, String> {
    // Ownership note: `history` is owned by this function; `fake_model` only
    // borrows it immutably (&[String]), so the harness keeps full control.
    let mut history = vec![format!("user: {task}")];

    for step in 1..=max_steps {
        let action = fake_model(&history);
        println!("step {step}: model -> {action:?}");
        match action {
            Action::Answer(text) => return Ok(text),
            Action::Tool { name: "add", input } => {
                let out = add(&input)?;
                println!("step {step}: harness ran add({input}) = {out}");
                history.push(format!("tool[add]: {out}"));
            }
            Action::Tool { name, .. } => return Err(format!("unknown tool `{name}`")),
        }
    }
    Err(format!("no answer within {max_steps} steps"))
}

fn main() {
    match run("What is 17 + 25?", 5) {
        Ok(answer) => println!("final: {answer}"),
        Err(e) => eprintln!("error: {e}"),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn add_parses_and_sums() {
        assert_eq!(add("17 25"), Ok("42".into()));
        assert!(add("17 abc").is_err());
    }

    #[test]
    fn loop_reaches_answer() {
        assert_eq!(run("What is 17 + 25?", 5), Ok("The total is 42.".into()));
    }

    #[test]
    fn step_limit_stops_loop() {
        assert!(run("What is 17 + 25?", 1).is_err());
    }
}
