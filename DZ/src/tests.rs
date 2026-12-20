use super::*;

#[test]
fn empty_average() {
    assert_eq!(Stats::default().average(), None);
}

#[test]
fn overall_average_uses_every_grade() {
    // Среднее всех оценок равно 4, а среднее двух средних равно 3,5.
    let (subjects, all) = analyze("А;5\nБ;2\nА;5").unwrap();
    assert_eq!(subjects["А"].count, 2);
    assert_eq!(subjects["Б"].failures, 1);
    assert_eq!(all.average(), Some(4.0));
}

#[test]
fn whitespace_and_windows_lines() {
    let (subjects, _) = analyze(" Физика ; 3\r\n\r\nФизика;4").unwrap();
    assert_eq!(subjects.len(), 1);
    assert_eq!(subjects["Физика"].average(), Some(3.5));
}

#[test]
fn invalid_rows() {
    for row in [";4", "А", "А;1", "А;6", "А;три", "А;4;5"] {
        let input = format!("Б;5\n\n{row}");
        let error = analyze(&input).unwrap_err();
        assert!(error.contains("Строка 3"), "{row}");
    }
}

#[test]
fn blank_file() {
    assert!(analyze("  \n\t").is_err());
}

#[test]
fn demo_totals() {
    let (_, all) = analyze(include_str!("../examples/grades.txt")).unwrap();
    assert_eq!((all.count, all.failures), (8, 1));
    assert_eq!(all.average(), Some(4.0));
}
