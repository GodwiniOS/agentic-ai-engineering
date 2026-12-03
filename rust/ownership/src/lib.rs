//! Day 02 — ownership and borrowing, using agent-shaped examples.
//!
//! The three rules:
//! 1. Every value has exactly one owner.
//! 2. When the owner goes out of scope, the value is dropped (freed).
//! 3. You can have EITHER many shared borrows (&T) OR one mutable borrow (&mut T), never both.
//!
//! Run `cargo test` and read each test top to bottom. Every test has a
//! `// TRY:` comment: make that change, predict the compiler error, then run it.

#[derive(Debug, Clone, PartialEq)]
pub struct Message {
    pub role: String,
    pub text: String,
}

impl Message {
    pub fn user(text: &str) -> Self {
        Self {
            role: "user".into(),
            text: text.into(),
        }
    }
}

/// Takes OWNERSHIP of the history. The caller can't use it afterwards.
/// Use this when the function is the history's final destination (e.g. archiving).
pub fn archive(history: Vec<Message>) -> usize {
    history.len()
} // `history` is dropped (freed) here.

/// Borrows the history READ-ONLY (&). The caller keeps ownership.
/// This is how the harness lets a model *look at* the history without owning it.
pub fn count_words(history: &[Message]) -> usize {
    history
        .iter()
        .map(|m| m.text.split_whitespace().count())
        .sum()
}

/// Borrows the history MUTABLY (&mut). Only one such borrow may exist at a time.
/// This is how the harness appends a tool result.
pub fn push_tool_result(history: &mut Vec<Message>, output: &str) {
    history.push(Message {
        role: "tool".into(),
        text: output.into(),
    });
}

/// Returns a borrow tied to the input's lifetime: the result can't outlive `history`.
pub fn last_user_text(history: &[Message]) -> Option<&str> {
    history
        .iter()
        .rev()
        .find(|m| m.role == "user")
        .map(|m| m.text.as_str())
}

/// Keeps only the newest `keep` messages — a first taste of context-window trimming.
/// Takes `&mut` because it changes the vector in place.
pub fn trim_to_last(history: &mut Vec<Message>, keep: usize) {
    if history.len() > keep {
        history.drain(..history.len() - keep);
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn sample() -> Vec<Message> {
        vec![
            Message::user("what is 17 plus 25"),
            Message::user("and times 2"),
        ]
    }

    #[test]
    fn move_transfers_ownership() {
        let history = sample();
        assert_eq!(archive(history), 2);
        // TRY: uncomment the next line. Error E0382 "borrow of moved value".
        // println!("{:?}", history);
    }

    #[test]
    fn clone_makes_an_independent_copy() {
        let history = sample();
        let copy = history.clone(); // explicit, visible cost: Rust never copies a Vec silently
        assert_eq!(archive(copy), 2);
        assert_eq!(history.len(), 2); // original still usable
    }

    #[test]
    fn shared_borrow_keeps_ownership() {
        let history = sample();
        assert_eq!(count_words(&history), 8);
        assert_eq!(count_words(&history), 8); // can borrow as many times as we like
        assert_eq!(history.len(), 2);
    }

    #[test]
    fn mutable_borrow_changes_in_place() {
        let mut history = sample();
        push_tool_result(&mut history, "42");
        assert_eq!(history.last().unwrap().role, "tool");
        // TRY: make `history` immutable (remove `mut`). Error E0596.
    }

    #[test]
    fn borrowed_return_value() {
        let history = sample();
        let last = last_user_text(&history);
        assert_eq!(last, Some("and times 2"));
        // TRY: call `archive(history)` here, BEFORE the assert above.
        // Error E0505: can't move `history` while `last` still borrows from it.
    }

    #[test]
    fn trimming_context() {
        let mut history = sample();
        push_tool_result(&mut history, "42");
        trim_to_last(&mut history, 2);
        assert_eq!(history.len(), 2);
        assert_eq!(history[0].text, "and times 2");
    }

    #[test]
    fn one_mutable_or_many_shared() {
        let mut history = sample();
        let first = &history[0];
        assert_eq!(first.role, "user");
        // `first` is no longer used after the line above, so the borrow has ended
        // and a mutable borrow is now allowed.
        push_tool_result(&mut history, "ok");
        // TRY: move `assert_eq!(first.role, "user");` to AFTER push_tool_result. Error E0502.
        assert_eq!(history.len(), 3);
    }
}
